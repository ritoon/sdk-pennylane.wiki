package main

import (
	"context"
	"encoding/json"
	"fmt"
	"github.com/oapi-codegen/runtime/types"
	p "github.com/ritoon/sdk-pennylane"
	"io"
	"net/http"
	"os"
	"reflect"
	"strings"
)

type fixture struct {
	OperationID  string `json:"operationId"`
	RequestMedia string `json:"requestMedia"`
	Request      json.RawMessage
	Responses    []struct {
		Status  int
		Payload json.RawMessage
	}
}
type transport func(*http.Request) (*http.Response, error)

func (t transport) RoundTrip(r *http.Request) (*http.Response, error) { return t(r) }

type result struct {
	Operation, Phase string
	Errors           []string
}

func diff(want, got any, path string) []string {
	var out []string
	switch w := want.(type) {
	case map[string]any:
		g, ok := got.(map[string]any)
		if !ok {
			return []string{path + ": object lost"}
		}
		for k, v := range w {
			x, ok := g[k]
			if !ok {
				out = append(out, path+"/"+k+": field lost")
			} else {
				out = append(out, diff(v, x, path+"/"+k)...)
			}
		}
	case []any:
		g, ok := got.([]any)
		if !ok || len(w) != len(g) {
			return []string{path + ": array changed"}
		}
		for i, v := range w {
			out = append(out, diff(v, g[i], fmt.Sprintf("%s/%d", path, i))...)
		}
	default:
		if !reflect.DeepEqual(want, got) {
			out = append(out, fmt.Sprintf("%s: value changed (%v -> %v)", path, want, got))
		}
	}
	return out
}
func compare(want json.RawMessage, got []byte) []string {
	var a, b any
	if e := json.Unmarshal(want, &a); e != nil {
		return []string{e.Error()}
	}
	if e := json.Unmarshal(got, &b); e != nil {
		return []string{e.Error()}
	}
	return diff(a, b, "")
}
func run(f fixture, status int, payload json.RawMessage) (out []result) {
	defer func() {
		if r := recover(); r != nil {
			out = append(out, result{f.OperationID, "panic", []string{fmt.Sprint(r)}})
		}
	}()
	raw := string(payload)
	if raw == "" {
		raw = "{}"
	}
	c, e := p.New(p.Config{Token: "audit", HTTPClient: &http.Client{Transport: transport(func(r *http.Request) (*http.Response, error) {
		if f.RequestMedia == "application/json" {
			b, e := io.ReadAll(r.Body)
			var issues []string
			if e != nil {
				issues = []string{e.Error()}
			} else {
				issues = compare(f.Request, b)
			}
			out = append(out, result{f.OperationID, "request", issues})
		}
		return &http.Response{StatusCode: status, Header: http.Header{"Content-Type": {"application/json"}}, Body: io.NopCloser(strings.NewReader(raw)), Request: r}, nil
	})}})
	if e != nil {
		panic(e)
	}
	parts := strings.Split(f.OperationID, "-")
	for i, v := range parts {
		parts[i] = strings.ToUpper(v[:1]) + v[1:]
	}
	m := reflect.ValueOf(c).MethodByName(strings.Join(parts, "") + "WithResponse")
	if !m.IsValid() {
		panic("missing method")
	}
	args := []reflect.Value{reflect.ValueOf(context.Background())}
	for i := 1; i < m.Type().NumIn()-1; i++ {
		typ := m.Type().In(i)
		v := reflect.New(typ).Elem()
		switch typ.Kind() {
		case reflect.Int, reflect.Int64:
			v.SetInt(73)
		case reflect.Float32, reflect.Float64:
			v.SetFloat(73)
		case reflect.String:
			v.SetString("audit")
		case reflect.Pointer:
			v.Set(reflect.New(typ.Elem()))
		case reflect.Slice:
			if f.RequestMedia == "application/json" {
				if e := json.Unmarshal(f.Request, v.Addr().Interface()); e != nil {
					panic(e)
				}
			} else {
				v.Set(reflect.MakeSlice(typ, 0, 0))
			}
		case reflect.Struct:
			if f.RequestMedia == "application/json" {
				if e := json.Unmarshal(f.Request, v.Addr().Interface()); e != nil {
					out = append(out, result{f.OperationID, "request-unmarshal", []string{e.Error()}})
					return
				}
			}
			if field := v.FieldByName("File"); field.IsValid() {
				var file types.File
				file.InitFromBytes([]byte("audit"), "audit.pdf")
				field.Set(reflect.ValueOf(file))
			}
		default:
			panic(typ.String())
		}
		args = append(args, v)
	}
	r := m.Call(args)
	if !r[1].IsNil() {
		out = append(out, result{f.OperationID, "response-unmarshal", []string{fmt.Sprint(r[1].Interface())}})
		return
	}
	if payload != nil {
		field := r[0].Elem().FieldByName(fmt.Sprintf("JSON%d", status))
		if !field.IsValid() || field.IsNil() {
			out = append(out, result{f.OperationID, "response", []string{"decoded response missing"}})
			return
		}
		b, e := json.Marshal(field.Interface())
		var issues []string
		if e != nil {
			issues = []string{e.Error()}
		} else {
			issues = compare(payload, b)
		}
		out = append(out, result{f.OperationID, "response", issues})
	}
	return
}
func originalMain() {
	b, e := os.ReadFile("../fixtures.json")
	if e != nil {
		panic(e)
	}
	var fs []fixture
	if e = json.Unmarshal(b, &fs); e != nil {
		panic(e)
	}
	var all []result
	for _, f := range fs {
		if len(f.Responses) == 0 {
			all = append(all, run(f, 204, nil)...)
		} else {
			for _, r := range f.Responses {
				all = append(all, run(f, r.Status, r.Payload)...)
			}
		}
	}
	if e = json.NewEncoder(os.Stdout).Encode(all); e != nil {
		panic(e)
	}
}

func unionProblems(t reflect.Type, path string, seen map[reflect.Type]bool) []string {
	if t.Kind() == reflect.Pointer || t.Kind() == reflect.Slice || t.Kind() == reflect.Array {
		return unionProblems(t.Elem(), path, seen)
	}
	if t.Kind() != reflect.Struct || seen[t] {
		return nil
	}
	seen[t] = true
	var out []string
	for i := 0; i < t.NumField(); i++ {
		f := t.Field(i)
		if f.Name == "union" {
			marshaler := reflect.TypeOf((*json.Marshaler)(nil)).Elem()
			unmarshaler := reflect.TypeOf((*json.Unmarshaler)(nil)).Elem()
			if !t.Implements(marshaler) || !reflect.PointerTo(t).Implements(unmarshaler) {
				out = append(out, path+" : "+t.Name()+" sans MarshalJSON/UnmarshalJSON")
			}
		} else {
			out = append(out, unionProblems(f.Type, path+"/"+f.Name, seen)...)
		}
	}
	return out
}
func main() {
	b, e := os.ReadFile("../fixtures.json")
	if e != nil {
		panic(e)
	}
	var fs []fixture
	if e = json.Unmarshal(b, &fs); e != nil {
		panic(e)
	}
	c, e := p.New(p.Config{Token: "audit"})
	if e != nil {
		panic(e)
	}
	var report []result
	for _, f := range fs {
		parts := strings.Split(f.OperationID, "-")
		for i, v := range parts {
			parts[i] = strings.ToUpper(v[:1]) + v[1:]
		}
		m := reflect.ValueOf(c).MethodByName(strings.Join(parts, "") + "WithResponse")
		if f.RequestMedia != "" {
			for i := 1; i < m.Type().NumIn()-1; i++ {
				t := m.Type().In(i)
				if t.Kind() == reflect.Struct || t.Kind() == reflect.Slice {
					issues := unionProblems(t, "request", map[reflect.Type]bool{})
					if len(issues) > 0 {
						report = append(report, result{f.OperationID, "request-unions", issues})
					}
				}
			}
		}
	}
	file, e := os.Create("../union-audit.json")
	if e != nil {
		panic(e)
	}
	if e = json.NewEncoder(file).Encode(report); e != nil {
		panic(e)
	}
	file.Close()
	originalMain()
}
