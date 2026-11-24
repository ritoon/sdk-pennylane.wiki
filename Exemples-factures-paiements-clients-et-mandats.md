# Exemples : factures, paiements, clients et mandats

Ce guide présente un parcours de **facturation client** : créer le client, enregistrer son mandat SEPA signé, importer une facture existante, puis suivre son règlement. Les factures fournisseurs utilisent d’autres routes.

Les exemples HTTP utilisent la Company API v2. Les méthodes Go équivalentes et les exemples exécutables du SDK sont indiqués à chaque étape. Les valeurs sont fictives : adapter les fichiers avant exécution. Les POST créent réellement des données dans la société ciblée.

## Préparation

Prérequis : Bash, `curl` et `jq`. Définir `PENNYLANE_TOKEN` dans l’environnement sans l’inscrire dans le wiki ni dans Git. Avec un token Firm, définir également `PENNYLANE_COMPANY_ID` ; avec un token Company, la société est déjà fixée par le token.

```bash
BASE='https://app.pennylane.com/api/external/v2'
: "${PENNYLANE_TOKEN:?Définir PENNYLANE_TOKEN}"
AUTH=(-H "Authorization: Bearer $PENNYLANE_TOKEN")
if [ -n "${PENNYLANE_COMPANY_ID:-}" ]; then
  AUTH+=(-H "X-Company-Id: $PENNYLANE_COMPANY_ID")
fi
# Répertoire privé pour les requêtes et réponses de cet exemple.
umask 077
WORK=$(mktemp -d)
```

| Opération | Scope |
| --- | --- |
| Créer un client | `customers:all` |
| Enregistrer un mandat | `customer_mandates:all` |
| Téléverser le PDF | `file_attachments:all` |
| Importer une facture | `customer_invoices:all` |
| Lire la facture et ses paiements | `customer_invoices:readonly` ou `customer_invoices:all` |

Conserver durablement les identifiants de société, client, facture et mandat dans l’application métier. Les références externes facilitent la réconciliation mais ne remplacent pas les identifiants Pennylane.

## 1. Créer un client entreprise

Enregistrer ce JSON dans `$WORK/client.json` puis l’adapter. Utiliser une référence externe stable et propre à votre client.

```json
{
  "customer_type": "company",
  "name": "Société de démonstration",
  "external_reference": "DEMO-CLIENT-001",
  "billing_address": {
    "address": "8 rue de la Paix",
    "postal_code": "75002",
    "city": "Paris",
    "country_alpha2": "FR"
  }
}
```

```bash
curl --fail-with-body --silent --show-error "${AUTH[@]}" \
  -H 'Content-Type: application/json' \
  --data-binary @"$WORK/client.json" \
  "$BASE/customers" > "$WORK/client-reponse.json" &&
CLIENT_ID=$(jq -er '.id | select(. > 0)' "$WORK/client-reponse.json")
```

Résultat attendu : HTTP **201**, avec `id`. Arrêter le parcours si la commande échoue. Le champ `customer_type` permet aussi un client particulier, dont le schéma diffère.

**SDK Go :** exemple prêt à exécuter depuis la racine du dépôt :

```bash
CLIENT_ID=$(go run ./exemple creer-client < "$WORK/client.json")
```

Choisir l’exemple HTTP **ou** l’exemple Go pour éviter une double création. Le [code Go de création du client](https://github.com/ritoon/sdk-pennylane/blob/main/exemple/client.go) utilise `PostCustomerWithBodyWithResponse` et la variante entreprise `PostCustomerJSONBody0`.

Source : [Créer un client — Pennylane](https://pennylane.readme.io/reference/postcustomer).

## 2. Associer un mandat SEPA signé à ce client

L’association se fait dans `POST /sepa_mandates` via **`customer_id`**. Un IBAN enregistré sur la fiche client ne suffit pas à créer un mandat.

Enregistrer dans `$WORK/mandat.json` les informations du mandat effectivement signé. Les marqueurs IBAN/BIC ci-dessous doivent être remplacés ; `signed_at` est la date réelle de signature.

```json
{
  "identifier": "RUM-DEMO-001",
  "iban": "IBAN_DU_CLIENT",
  "bic": "BIC_DU_CLIENT",
  "signed_at": "2026-11-24",
  "sequence_type": "RCUR"
}
```

```bash
jq --argjson customer_id "$CLIENT_ID" '. + {customer_id: $customer_id}' \
  "$WORK/mandat.json" > "$WORK/mandat-requete.json"
curl --fail-with-body --silent --show-error "${AUTH[@]}" \
  -H 'Content-Type: application/json' \
  --data-binary @"$WORK/mandat-requete.json" \
  "$BASE/sepa_mandates" > "$WORK/mandat-reponse.json" &&
jq -e --argjson client "$CLIENT_ID" \
  'select(.customer.id == $client) | {id, customer}' "$WORK/mandat-reponse.json"
```

Résultat attendu : HTTP **201**. Conserver `id` et vérifier que `customer.id` correspond au client. Adapter `sequence_type` au mandat : `FRST`, `OOFF`, `RCUR` ou `FNAL`.

**SDK Go :** alternative à la commande HTTP :

```bash
go run ./exemple creer-mandat "$CLIENT_ID" < "$WORK/mandat.json"
```

Le [code Go du mandat](https://github.com/ritoon/sdk-pennylane/blob/main/exemple/mandat.go) appelle `PostSepaMandatesWithResponse` et affecte `CustomerId`.

Cet appel enregistre les données du mandat ; il ne fait pas signer un document au client et ne déclenche pas un prélèvement. Pour GoCardless, utiliser le parcours spécifique de [demande de mandat](https://pennylane.readme.io/reference/postgocardlessmandatemailrequests) ou d’[association d’un mandat existant](https://pennylane.readme.io/reference/postgocardlessmandateassociations). Ces objets ne sont pas interchangeables avec un mandat SEPA créé ici.

Source : [Créer un mandat SEPA — Pennylane](https://pennylane.readme.io/reference/postsepamandates).

## 3. Importer une facture client existante avec son PDF

Ce parcours importe une facture déjà émise par votre application : garder son numéro, sa date et son PDF. Il comporte deux appels : téléversement de la pièce, puis import des données structurées.

### Téléverser le PDF

```bash
PDF='/chemin/vers/facture.pdf'
curl --fail-with-body --silent --show-error "${AUTH[@]}" \
  -F "file=@${PDF};type=application/pdf" \
  "$BASE/file_attachments" > "$WORK/piece-reponse.json" &&
FILE_ATTACHMENT_ID=$(jq -er '.id | select(. > 0)' "$WORK/piece-reponse.json")
```

Résultat attendu : HTTP **201**. L’import suivant doit recevoir cet `id`, et non l’URL temporaire du fichier. [Contrat de téléversement](https://github.com/ritoon/sdk-pennylane/blob/main/docs/endpoints/postFileAttachments.md).

### Importer les données de la facture

Enregistrer ce JSON dans `$WORK/facture.json`. Exemple : prestation de 100 € HT, 20 € de TVA, 120 € TTC ; toutes les valeurs doivent correspondre au PDF.

```json
{
  "invoice_number": "DEMO-2026-001",
  "external_reference": "DEMO-FACTURE-001",
  "date": "2026-11-24",
  "deadline": "2026-12-24",
  "currency": "EUR",
  "currency_amount_before_tax": "100.00",
  "currency_tax": "20.00",
  "currency_amount": "120.00",
  "invoice_lines": [
    {
      "label": "Prestation de démonstration",
      "quantity": 1,
      "unit": "piece",
      "raw_currency_unit_price": "100.00",
      "vat_rate": "FR_200",
      "currency_tax": "20.00",
      "currency_amount": "120.00"
    }
  ]
}
```

```bash
jq --argjson customer_id "$CLIENT_ID" \
   --argjson file_attachment_id "$FILE_ATTACHMENT_ID" \
   '. + {customer_id: $customer_id, file_attachment_id: $file_attachment_id}' \
   "$WORK/facture.json" > "$WORK/facture-requete.json"
curl --fail-with-body --silent --show-error "${AUTH[@]}" \
  -H 'Content-Type: application/json' \
  --data-binary @"$WORK/facture-requete.json" \
  "$BASE/customer_invoices/import" > "$WORK/facture-reponse.json" &&
FACTURE_ID=$(jq -er '.id | select(. > 0)' "$WORK/facture-reponse.json")
```

Résultat attendu : HTTP **201**. Pennylane conserve les montants fournis : vérifier HT + TVA = TTC et la somme des lignes. Un HTTP **409** peut indiquer que la pièce vient d’être téléversée et n’est pas encore disponible.

**SDK Go :** `PostFileAttachmentsWithResponse` puis `ImportCustomerInvoicesWithResponse`. Ce fragment s’insère dans une fonction disposant de `ctx`, `c` et renvoyant une erreur ; il reprend les fichiers préparés ci-dessus :

```go
pdf, err := os.ReadFile(pdfPath)
if err != nil { return err }
var upload pennylane.PostFileAttachmentsMultipartRequestBody
upload.File.InitFromBytes(pdf, "facture.pdf")
u, err := c.PostFileAttachmentsWithResponse(ctx, nil, upload)
if err != nil { return err }
if u.JSON201 == nil { return fmt.Errorf("téléversement : HTTP %d", u.StatusCode()) }

raw, err := os.ReadFile(invoiceJSONPath)
if err != nil { return err }
var body pennylane.ImportCustomerInvoicesJSONRequestBody
if err := json.Unmarshal(raw, &body); err != nil { return err }
body.CustomerId = customerID // int64
body.FileAttachmentId = u.JSON201.Id
r, err := c.ImportCustomerInvoicesWithResponse(ctx, nil, body)
if err != nil { return err }
if r.JSON201 == nil { return fmt.Errorf("import : HTTP %d", r.StatusCode()) }
fmt.Println("ID facture :", r.JSON201.Id)
```

Pour initialiser `c`, utiliser `pennylane.New(pennylane.Config{Token: os.Getenv("PENNYLANE_TOKEN")})` et gérer l’erreur ; ajouter `CompanyID` avec un token Firm. Imports nécessaires au fragment : `encoding/json`, `fmt`, `os` et `pennylane "github.com/ritoon/sdk-pennylane"`.

### Cas Factur-X et transmission électronique

L’exemple précédent n’active pas la conversion électronique. Pour un PDF simple destiné à la plateforme agréée, consulter les exigences de `convert_to_e_invoice: true`. Pour un PDF contenant déjà du XML Factur-X, utiliser `/customer_invoices/e_invoices/imports` (`CreateCustomerInvoiceEInvoiceImportWithResponse`). L’import et la transmission constituent des opérations distinctes ; ne pas assimiler un import réussi à un envoi réussi.

Sources : [Importer une facture](https://pennylane.readme.io/reference/importcustomerinvoices), [importer une e-facture](https://pennylane.readme.io/reference/createcustomerinvoiceeinvoiceimport).

## 4. Suivre l’état du paiement

Relire la facture à partir de son **ID Pennylane** :

```bash
curl --fail-with-body --silent --show-error "${AUTH[@]}" \
  "$BASE/customer_invoices/$FACTURE_ID" > "$WORK/etat-facture.json" &&
jq '{id, invoice_number, status, paid, remaining_amount_with_tax, currency, deadline}' \
  "$WORK/etat-facture.json"
```

| Champ | Utilisation |
| --- | --- |
| `paid` | Indicateur de facture payée dans Pennylane |
| `status` | Statut métier, notamment `paid`, `partially_paid`, `upcoming`, `late` ; il existe aussi des statuts de brouillon, annulation, etc. |
| `remaining_amount_with_tax` | Reste à payer TTC ; une valeur `null` signifie une information indisponible, pas zéro |
| `deadline` | Échéance de la facture |

Conserver les montants comme décimaux exacts, sans calcul en flottants binaires. Le statut reflète les données connues de Pennylane : la synchronisation bancaire et le rapprochement peuvent modifier l’état ultérieurement. `e_invoicing.status` décrit un autre cycle de vie et ne remplace pas ces champs de paiement.

**SDK Go :**

```go
r, err := c.GetCustomerInvoiceWithResponse(ctx, factureID, nil) // factureID : int
if err != nil { return err }
if r.JSON200 == nil { return fmt.Errorf("lecture facture : HTTP %d", r.StatusCode()) }
f := r.JSON200
// L’encodage conserve correctement une valeur nullable pour le reste à payer.
return json.NewEncoder(os.Stdout).Encode(map[string]any{
    "id": f.Id, "status": f.Status, "paid": f.Paid,
    "remaining_amount_with_tax": f.RemainingAmountWithTax,
})
```

Pour consulter les paiements associés :

```bash
curl --fail-with-body --silent --show-error "${AUTH[@]}" \
  "$BASE/customer_invoices/$FACTURE_ID/payments?limit=100" \
  > "$WORK/paiements.json" && jq . "$WORK/paiements.json"
```

Cet appel ne lit qu’une page. Tant que `has_more` vaut `true`, refaire la requête avec `--get --data-urlencode "cursor=..."` en utilisant `next_cursor`, et garder les mêmes paramètres. La méthode Go correspondante est `GetCustomerInvoicePaymentsWithResponse`. Les transactions rapprochées sont accessibles séparément avec `GetCustomerInvoiceMatchedTransactionsWithResponse`.

Pour un suivi régulier, relire les factures encore ouvertes à une fréquence adaptée et enregistrer les changements. Ne pas marquer une facture payée simplement parce qu’un mandat existe ou qu’une demande de prélèvement a été envoyée.

Sources : [Lire une facture](https://pennylane.readme.io/reference/getcustomerinvoice), [contrat des paiements](https://github.com/ritoon/sdk-pennylane/blob/main/docs/endpoints/getCustomerInvoicePayments.md).

## Erreurs et validation

Vérifier chaque réponse avant de poursuivre : **401** authentification, **403** droits ou accès, **422** données rejetées. Pour **429**, respecter `Retry-After`. Après une coupure réseau sur un POST, rechercher d’abord si l’objet a été créé avant de recommencer ; une référence externe n’est pas une garantie universelle d’idempotence.

Exemples préparés le 24 novembre 2026 à partir du SDK et des pages officielles accessibles. Les schémas détaillés de certaines pages `.md` n’étaient pas accessibles lors de la vérification : les types correspondants proviennent du contrat versionné dans le SDK. Aucun appel métier réel à Pennylane n’a été exécuté pour rédiger cette page.
