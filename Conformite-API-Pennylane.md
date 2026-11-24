# Conformité de l’implémentation à la documentation Pennylane

**Couverture SDK : ✅ présent · 🟡 incomplet (manque identifié) · ❌ absent**

**Conformité documentaire : ✅ vérifiée · 🟡 écart identifié · ⚪ non vérifiée**

**Validation sandbox : ✅ scénario validé · 🟡 échec ou limitation identifié · ⚪ non testée**

État au **24 novembre 2026**, pour la **Company API v2**, sur le [commit `a90a8fda3835`](https://github.com/ritoon/sdk-pennylane/commit/a90a8fda3835c9b1d102f23102a29dd7cec46bc5). Les API Firm et Firm Group distinctes ne font pas partie de ce SDK.

Les rubriques, l’ordre et les noms anglais ci-dessous reproduisent l’[index officiel Pennylane](https://pennylane.readme.io/llms.txt) consulté à cette date. Aucun tri alphabétique ni traduction des intitulés n’est appliqué. Les chemins HTTP et méthodes Go proviennent du contrat embarqué ; le lien officiel permet de consulter le contrat publié.

## Résultat de la vérification

| Contrôle | Résultat |
| --- | --- |
| Endpoints HTTP de l’index officiel | 186 |
| Endpoints présents dans le SDK | 186 / 186 |
| Endpoints absents | 0 |
| Tests de contrat HTTP par opération | 186 / 186 réussis |
| Suite `go test ./...` | Réussie : SDK, exemples, générateur de documentation et générateur de contrat |
| Comparaison exhaustive des champs avec les schémas officiels actuels | Non réalisée ; conformité complète non établie |
| Validation sur l’API Pennylane réelle | Non réalisée |

**Les 186 endpoints sont présents et leurs tests de contrat passent. Aucun manque d’endpoint n’a été identifié.** La comparaison exhaustive avec les schémas officiels actuels et les essais en sandbox restent à réaliser : ils sont indiqués séparément comme **non vérifiés / non testés**, et non comme des implémentations partielles.

## Signification des colonnes

- **Couverture SDK** : présence de la méthode et des types associés dans le SDK. ✅ présent ne certifie pas à lui seul la conformité de tous les champs. 🟡 incomplet exige un manque concret documenté ; ❌ absent signifie qu’aucune opération correspondante n’existe.
- **Conformité documentaire** : comparaison datée entre la documentation officielle et les paramètres, corps et réponses implémentés. ✅ vérifiée exige une comparaison terminée et les tests correspondants réussis ; 🟡 écart identifié doit préciser l’écart ; ⚪ non vérifiée indique un contrôle restant à effectuer.
- **Validation sandbox** : exécution d’un scénario contre Pennylane avec des données de test. ✅ scénario validé doit être accompagné d’une preuve datée et de son périmètre. Cela ne signifie pas que toutes les variantes métier sont validées. Une fonction indisponible dans la sandbox est signalée comme limitation de l’environnement, pas comme défaut du SDK.

L’accès à certaines fiches Markdown détaillées a échoué pendant la première vérification. Ce problème d’accès documentaire ne constitue pas un défaut de l’implémentation.

La colonne **Implémentation / preuve** donne la méthode Go et sa fiche de contrat versionnée. « Test OK » désigne le sous-test `TestOperationHTTPContracts/<operationId>`. Il vérifie notamment méthode et chemin HTTP, contexte société, présence des paramètres de requête obligatoires, type de contenu, transport multipart et décodage des statuts déclarés. Ses réponses synthétiques ne valident pas tous les champs, unions, contraintes ou règles métier.

Preuves : [contrat OpenAPI embarqué](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/internal/spec/company.json), [tests de contrat](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/contract_test.go), [client généré](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/api.gen.go), [adaptateurs multipart](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/multipart.go).

## Tableau des endpoints


### Accounting


**Journals**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List journals | `GET /api/external/v2/journals` | [`GetJournalsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getJournals.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getjournals) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a journal | `GET /api/external/v2/journals/{id}` | [`GetJournalWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getJournal.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getjournal) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a journal | `POST /api/external/v2/journals` | [`PostJournalsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postJournals.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postjournals) |

**Ledger Accounts**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List Ledger Accounts | `GET /api/external/v2/ledger_accounts` | [`GetLedgerAccountsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getLedgerAccounts.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgeraccounts) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get a ledger account | `GET /api/external/v2/ledger_accounts/{id}` | [`GetLedgerAccountWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getLedgerAccount.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgeraccount) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a ledger account | `POST /api/external/v2/ledger_accounts` | [`PostLedgerAccountsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postLedgerAccounts.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postledgeraccounts) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a ledger account | `PUT /api/external/v2/ledger_accounts/{id}` | [`UpdateLedgerAccountWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/updateLedgerAccount.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updateledgeraccount) |

**Ledger Attachments**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Upload a file | `POST /api/external/v2/ledger_attachments` | [`PostLedgerAttachmentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postLedgerAttachments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postledgerattachments) |

**Ledger Entries**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List Ledger Entries | `GET /api/external/v2/ledger_entries` | [`GetLedgerEntriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getLedgerEntries.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentries) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List ledger entry lines of a Ledger Entry | `GET /api/external/v2/ledger_entries/{ledger_entry_id}/ledger_entry_lines` | [`GetLedgerEntriesLedgerEntryLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getLedgerEntriesLedgerEntryLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentriesledgerentrylines) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a Ledger entry | `GET /api/external/v2/ledger_entries/{id}` | [`GetLedgerEntryWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getLedgerEntry.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentry) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a ledger entry | `POST /api/external/v2/ledger_entries` | [`PostLedgerEntriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postLedgerEntries.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postledgerentries) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a ledger entry | `PUT /api/external/v2/ledger_entries/{id}` | [`PutLedgerEntriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putLedgerEntries.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putledgerentries) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List DMS files of a Ledger Entry | `GET /api/external/v2/ledger_entries/{ledger_entry_id}/dms_files` | [`GetLedgerEntriesDmsFilesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getLedgerEntriesDmsFiles.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentriesdmsfiles) |

**Ledger Entry Lines**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List ledger entry lines | `GET /api/external/v2/ledger_entry_lines` | [`GetLedgerEntryLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getLedgerEntryLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentrylines) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a Ledger entry line | `GET /api/external/v2/ledger_entry_lines/{id}` | [`GetLedgerEntryLineWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getLedgerEntryLine.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentryline) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List ledger entry lines lettered to a given ledger entry line | `GET /api/external/v2/ledger_entry_lines/{ledger_entry_line_id}/lettered_ledger_entry_lines` | [`GetLedgerEntryLinesLetteredLedgerEntryLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getLedgerEntryLinesLetteredLedgerEntryLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentrylinesletteredledgerentrylines) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List categories of a Ledger Entry line | `GET /api/external/v2/ledger_entry_lines/{ledger_entry_line_id}/categories` | [`GetLedgerEntryLinesCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getLedgerEntryLinesCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentrylinescategories) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Link Analytical Categories to a Ledger Entry line | `PUT /api/external/v2/ledger_entry_lines/{ledger_entry_line_id}/categories` | [`PutLedgerEntryLinesCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putLedgerEntryLinesCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putledgerentrylinescategories) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Letter ledger entry lines | `POST /api/external/v2/ledger_entry_lines/lettering` | [`PostLedgerEntryLinesLetterWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postLedgerEntryLinesLetter.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postledgerentrylinesletter) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Unletter ledger entry lines | `DELETE /api/external/v2/ledger_entry_lines/lettering` | [`DeleteLedgerEntryLinesUnletterWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/deleteLedgerEntryLinesUnletter.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/deleteledgerentrylinesunletter) |

**Trial balance**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get the trial balance | `GET /api/external/v2/trial_balance` | [`GetTrialBalanceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getTrialBalance.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/gettrialbalance) |

**Fiscal years**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List Company's Fiscal Years | `GET /api/external/v2/fiscal_years` | [`CompanyFiscalYearsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/company-fiscal-years.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/company-fiscal-years) |

### Accounting exports


**Exports**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create an Analytical General Ledger export | `POST /api/external/v2/exports/analytical_general_ledgers` | [`ExportAnalyticalGeneralLedgerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/exportAnalyticalGeneralLedger.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/exportanalyticalgeneralledger) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve an Analytical General Ledger export | `GET /api/external/v2/exports/analytical_general_ledgers/{id}` | [`GetAnalyticalGeneralLedgerExportWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getAnalyticalGeneralLedgerExport.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getanalyticalgeneralledgerexport) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a General Ledger export | `POST /api/external/v2/exports/general_ledgers` | [`ExportGeneralLedgerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/exportGeneralLedger.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/exportgeneralledger) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a General Ledger export | `GET /api/external/v2/exports/general_ledgers/{id}` | [`GetGeneralLedgerExportWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getGeneralLedgerExport.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getgeneralledgerexport) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a FEC export | `POST /api/external/v2/exports/fecs` | [`ExportFecWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/exportFec.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/exportfec) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a FEC export | `GET /api/external/v2/exports/fecs/{id}` | [`GetFecExportWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getFecExport.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getfecexport) |

### Analytics


**Category Groups**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List category groups | `GET /api/external/v2/category_groups` | [`GetCategoryGroupsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCategoryGroups.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcategorygroups) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a category group | `GET /api/external/v2/category_groups/{id}` | [`GetCategoryGroupWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCategoryGroup.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcategorygroup) |

**Categories**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List categories of a category group | `GET /api/external/v2/category_groups/{category_group_id}/categories` | [`GetCategoryGroupCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCategoryGroupCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcategorygroupcategories) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List categories | `GET /api/external/v2/categories` | [`GetCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcategories) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a category | `GET /api/external/v2/categories/{id}` | [`GetCategoryWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCategory.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcategory) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a category | `POST /api/external/v2/categories` | [`PostCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcategories) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a category | `PUT /api/external/v2/categories/{id}` | [`UpdateCategoryWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/updateCategory.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updatecategory) |

### Billing Subscriptions


**Billing Subscriptions**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List billing subscriptions | `GET /api/external/v2/billing_subscriptions` | [`GetBillingSubscriptionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getBillingSubscriptions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbillingsubscriptions) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get a billing subscription | `GET /api/external/v2/billing_subscriptions/{id}` | [`GetBillingSubscriptionWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getBillingSubscription.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbillingsubscription) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a billing subscription | `POST /api/external/v2/billing_subscriptions` | [`PostBillingSubscriptionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postBillingSubscriptions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postbillingsubscriptions) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a billing subscription | `PUT /api/external/v2/billing_subscriptions/{id}` | [`PutBillingSubscriptionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putBillingSubscriptions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putbillingsubscriptions) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List invoice lines for a billing subscription | `GET /api/external/v2/billing_subscriptions/{billing_subscription_id}/invoice_lines` | [`GetBillingSubscriptionInvoiceLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getBillingSubscriptionInvoiceLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbillingsubscriptioninvoicelines) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List the invoice line sections of a billing subscription | `GET /api/external/v2/billing_subscriptions/{billing_subscription_id}/invoice_line_sections` | [`GetBillingSubscriptionInvoiceLineSectionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getBillingSubscriptionInvoiceLineSections.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbillingsubscriptioninvoicelinesections) |

### Changelogs


**Changelogs**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get customer invoices changes events | `GET /api/external/v2/changelogs/customer_invoices` | [`GetCustomerInvoicesChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerInvoicesChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoiceschanges) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get supplier invoices changes events | `GET /api/external/v2/changelogs/supplier_invoices` | [`GetSupplierInvoicesChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getSupplierInvoicesChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierinvoiceschanges) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get customer changes events | `GET /api/external/v2/changelogs/customers` | [`GetCustomerChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerchanges) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get supplier changes events | `GET /api/external/v2/changelogs/suppliers` | [`GetSupplierChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getSupplierChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierchanges) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get product change events | `GET /api/external/v2/changelogs/products` | [`GetProductChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getProductChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getproductchanges) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get ledger entry line change events | `GET /api/external/v2/changelogs/ledger_entry_lines` | [`GetLedgerEntryLineChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getLedgerEntryLineChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentrylinechanges) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get transaction change events | `GET /api/external/v2/changelogs/transactions` | [`GetTransactionChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getTransactionChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/gettransactionchanges) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get quotes changes events | `GET /api/external/v2/changelogs/quotes` | [`GetQuoteChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getQuoteChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getquotechanges) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get ledger entry change events | `GET /api/external/v2/changelogs/ledger_entries` | [`GetLedgerEntriesChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getLedgerEntriesChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentrieschanges) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get ledger entry line category change events | `GET /api/external/v2/changelogs/ledger_entry_lines_categories` | [`GetLedgerEntryLinesCategoryChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getLedgerEntryLinesCategoryChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentrylinescategorychanges) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get ledger entry category change events | `GET /api/external/v2/changelogs/ledger_entries_categories` | [`GetLedgerEntriesCategoryChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getLedgerEntriesCategoryChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentriescategorychanges) |

### COMMERCIAL DOCUMENTS


**Commercial Documents**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List commercial documents | `GET /api/external/v2/commercial_documents` | [`ListCommercialDocumentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/listCommercialDocuments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/listcommercialdocuments) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a commercial document | `PUT /api/external/v2/commercial_documents/{id}` | [`UpdateCommercialDocumentWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/updateCommercialDocument.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updatecommercialdocument) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a commercial document | `GET /api/external/v2/commercial_documents/{id}` | [`GetCommercialDocumentWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCommercialDocument.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcommercialdocument) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List invoice line sections for a commercial document | `GET /api/external/v2/commercial_documents/{commercial_document_id}/invoice_line_sections` | [`GetCommercialDocumentInvoiceLineSectionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCommercialDocumentInvoiceLineSections.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcommercialdocumentinvoicelinesections) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List invoice lines for a commercial document | `GET /api/external/v2/commercial_documents/{commercial_document_id}/invoice_lines` | [`GetCommercialDocumentInvoiceLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCommercialDocumentInvoiceLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcommercialdocumentinvoicelines) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List appendices of a commercial document | `GET /api/external/v2/commercial_documents/{commercial_document_id}/appendices` | [`GetCommercialDocumentAppendicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCommercialDocumentAppendices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcommercialdocumentappendices) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a commercial document | `POST /api/external/v2/commercial_documents` | [`PostCommercialDocumentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postCommercialDocuments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcommercialdocuments) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Upload an appendix for a commercial document | `POST /api/external/v2/commercial_documents/{commercial_document_id}/appendices` | [`PostCommercialDocumentAppendicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postCommercialDocumentAppendices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcommercialdocumentappendices) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Send a commercial document by email | `POST /api/external/v2/commercial_documents/{id}/send_by_email` | [`SendByEmailCommercialDocumentWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/sendByEmailCommercialDocument.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/sendbyemailcommercialdocument) |

**Category Groups**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a category group | `POST /api/external/v2/category_groups` | [`PostCategoryGroupsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postCategoryGroups.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcategorygroups) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a category group | `PUT /api/external/v2/category_groups/{id}` | [`PutCategoryGroupWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putCategoryGroup.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putcategorygroup) |

### COMPANY


**Company**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Company features | `GET /api/external/v2/company/features` | [`GetCompanyFeaturesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCompanyFeatures.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcompanyfeatures) |

### Customer Invoices


**Customer Invoices**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List customer invoices | `GET /api/external/v2/customer_invoices` | [`GetCustomerInvoicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerInvoices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoices) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List invoice line sections for a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/invoice_line_sections` | [`GetCustomerInvoiceInvoiceLineSectionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerInvoiceInvoiceLineSections.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoiceinvoicelinesections) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List invoice lines for a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/invoice_lines` | [`GetCustomerInvoiceInvoiceLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerInvoiceInvoiceLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoiceinvoicelines) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List payments for a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/payments` | [`GetCustomerInvoicePaymentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerInvoicePayments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoicepayments) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List matched transactions for a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/matched_transactions` | [`GetCustomerInvoiceMatchedTransactionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerInvoiceMatchedTransactions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoicematchedtransactions) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List appendices of a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/appendices` | [`GetCustomerInvoiceAppendicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerInvoiceAppendices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoiceappendices) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List categories of a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/categories` | [`GetCustomerInvoiceCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerInvoiceCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoicecategories) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a customer invoice | `GET /api/external/v2/customer_invoices/{id}` | [`GetCustomerInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoice) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Upload an appendix for a customer invoice | `POST /api/external/v2/customer_invoices/{customer_invoice_id}/appendices` | [`PostCustomerInvoiceAppendicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postCustomerInvoiceAppendices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcustomerinvoiceappendices) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Send a customer invoice by email | `POST /api/external/v2/customer_invoices/{id}/send_by_email` | [`SendByEmailCustomerInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/sendByEmailCustomerInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/sendbyemailcustomerinvoice) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a customer invoice | `POST /api/external/v2/customer_invoices` | [`PostCustomerInvoicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postCustomerInvoices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcustomerinvoices) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Import an invoice with file attached | `POST /api/external/v2/customer_invoices/import` | [`ImportCustomerInvoicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/importCustomerInvoices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/importcustomerinvoices) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Link a credit note to a customer invoice | `POST /api/external/v2/customer_invoices/{id}/link_credit_note` | [`LinkCreditNoteWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/linkCreditNote.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/linkcreditnote) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a customer invoice from a quote | `POST /api/external/v2/customer_invoices/create_from_quote` | [`CreateCustomerInvoiceFromQuoteWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/createCustomerInvoiceFromQuote.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/createcustomerinvoicefromquote) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Import a customer e-invoice | `POST /api/external/v2/customer_invoices/e_invoices/imports` | [`CreateCustomerInvoiceEInvoiceImportWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/createCustomerInvoiceEInvoiceImport.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/createcustomerinvoiceeinvoiceimport) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Send a customer e-invoice to PA | `POST /api/external/v2/customer_invoices/{id}/send_to_pa` | [`SendToPaCustomerInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/sendToPaCustomerInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/sendtopacustomerinvoice) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a customer invoice | `PUT /api/external/v2/customer_invoices/{id}` | [`UpdateCustomerInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/updateCustomerInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updatecustomerinvoice) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Mark a customer invoice as paid | `PUT /api/external/v2/customer_invoices/{id}/mark_as_paid` | [`MarkAsPaidCustomerInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/markAsPaidCustomerInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/markaspaidcustomerinvoice) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Categorize a customer invoice | `PUT /api/external/v2/customer_invoices/{customer_invoice_id}/categories` | [`PutCustomerInvoiceCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putCustomerInvoiceCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putcustomerinvoicecategories) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update an Imported customer invoice | `PUT /api/external/v2/customer_invoices/{id}/update_imported` | [`UpdateImportedCustomerInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/updateImportedCustomerInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updateimportedcustomerinvoice) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Turn the draft invoice into a finalized invoice. | `PUT /api/external/v2/customer_invoices/{id}/finalize` | [`FinalizeCustomerInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/finalizeCustomerInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/finalizecustomerinvoice) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Delete draft invoice | `DELETE /api/external/v2/customer_invoices/{id}` | [`DeleteCustomerInvoicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/deleteCustomerInvoices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/deletecustomerinvoices) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List custom header fields for a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/custom_header_fields` | [`GetCustomerInvoiceCustomHeaderFieldsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerInvoiceCustomHeaderFields.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoicecustomheaderfields) |

**Products**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List products | `GET /api/external/v2/products` | [`GetProductsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getProducts.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getproducts) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a product | `GET /api/external/v2/products/{id}` | [`GetProductWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getProduct.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getproduct) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a product | `POST /api/external/v2/products` | [`PostProductsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postProducts.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postproducts-1) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a product | `PUT /api/external/v2/products/{id}` | [`PutProductWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putProduct.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putproduct) |

**Customer Invoice Templates**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List customer invoice templates | `GET /api/external/v2/customer_invoice_templates` | [`GetCustomerInvoiceTemplatesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerInvoiceTemplates.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoicetemplates) |

**Customers**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Delete a contact of a customer | `DELETE /api/external/v2/customers/{customer_id}/contacts/{id}` | [`DeleteCustomerContactWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/deleteCustomerContact.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/deletecustomercontact) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a contact of a customer | `PUT /api/external/v2/customers/{customer_id}/contacts/{id}` | [`PutCustomerContactWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putCustomerContact.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putcustomercontact) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a contact of a customer | `POST /api/external/v2/customers/{customer_id}/contacts` | [`PostCustomerContactWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postCustomerContact.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcustomercontact) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a contact of a customer | `GET /api/external/v2/customers/{customer_id}/contacts/{id}` | [`GetCustomerContactWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerContact.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomercontact) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List contacts of a customer | `GET /api/external/v2/customers/{customer_id}/contacts` | [`GetCustomerContactsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerContacts.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomercontacts) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a company customer | `GET /api/external/v2/company_customers/{id}` | [`GetCompanyCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCompanyCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcompanycustomer) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve an individual customer | `GET /api/external/v2/individual_customers/{id}` | [`GetIndividualCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getIndividualCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getindividualcustomer) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List customers (company and individual) | `GET /api/external/v2/customers` | [`GetCustomersWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomers.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomers) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a customer | `GET /api/external/v2/customers/{id}` | [`GetCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomer) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List eligible electronic billing addresses for a customer | `GET /api/external/v2/customers/{customer_id}/electronic_billing_addresses` | [`GetCustomerElectronicBillingAddressesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerElectronicBillingAddresses.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerelectronicbillingaddresses) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a customer (company or individual) | `POST /api/external/v2/customers` | [`PostCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcustomer) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a company customer | `POST /api/external/v2/company_customers` | [`PostCompanyCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postCompanyCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcompanycustomer) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create an individual customer | `POST /api/external/v2/individual_customers` | [`PostIndividualCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postIndividualCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postindividualcustomer) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a customer (company or individual) | `PUT /api/external/v2/customers/{id}` | [`PutCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putcustomer) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a company customer | `PUT /api/external/v2/company_customers/{id}` | [`PutCompanyCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putCompanyCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putcompanycustomer) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update an individual customer | `PUT /api/external/v2/individual_customers/{id}` | [`PutIndividualCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putIndividualCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putindividualcustomer) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List categories of a customer | `GET /api/external/v2/customers/{customer_id}/categories` | [`GetCustomerCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomercategories) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Categorize a customer | `PUT /api/external/v2/customers/{customer_id}/categories` | [`PutCustomerCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putCustomerCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putcustomercategories) |

### File upload


**File Attachments**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Upload a file | `POST /api/external/v2/file_attachments` | [`PostFileAttachmentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postFileAttachments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postfileattachments) |

### Mandates


**Mandates**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a SEPA mandate | `POST /api/external/v2/sepa_mandates` | [`PostSepaMandatesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postSepaMandates.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postsepamandates) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List SEPA mandates | `GET /api/external/v2/sepa_mandates` | [`GetSepaMandatesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getSepaMandates.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsepamandates) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get a SEPA mandate | `GET /api/external/v2/sepa_mandates/{id}` | [`GetSepaMandateWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getSepaMandate.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsepamandate) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List mandate migration candidates | `GET /api/external/v2/pro_account/mandate_migrations` | [`GetProAccountMandateMigrationsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getProAccountMandateMigrations.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getproaccountmandatemigrations) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Send a Pro Account SEPA mandate request | `POST /api/external/v2/pro_account/mandate_requests` | [`PostProAccountMandateMailRequestsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postProAccountMandateMailRequests.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postproaccountmandatemailrequests) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Migrate a mandate to Pro Account | `POST /api/external/v2/pro_account/mandate_migrations` | [`PostProAccountMandateMigrationsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postProAccountMandateMigrations.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postproaccountmandatemigrations) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a SEPA mandate | `PUT /api/external/v2/sepa_mandates/{id}` | [`PutSepaMandateWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putSepaMandate.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putsepamandate) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List Pro Account payment mandates | `GET /api/external/v2/pro_account/mandates` | [`GetProAccountMandatesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getProAccountMandates.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getproaccountmandates) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Delete a SEPA mandate | `DELETE /api/external/v2/sepa_mandates/{id}` | [`DeleteSepaMandateWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/deleteSepaMandate.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/deletesepamandate) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List gocardless mandates | `GET /api/external/v2/gocardless_mandates` | [`GetGocardlessMandatesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getGocardlessMandates.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getgocardlessmandates) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get a Gocardless mandate | `GET /api/external/v2/gocardless_mandates/{id}` | [`GetGocardlessMandateWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getGocardlessMandate.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getgocardlessmandate) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Send a GoCardless mandate email request | `POST /api/external/v2/gocardless_mandates/mail_requests` | [`PostGocardlessMandateMailRequestsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postGocardlessMandateMailRequests.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postgocardlessmandatemailrequests) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Associate a GoCardless mandate to a customer | `POST /api/external/v2/gocardless_mandates/{gocardless_mandate_id}/associations` | [`PostGocardlessMandateAssociationsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postGocardlessMandateAssociations.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postgocardlessmandateassociations) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Cancel a Gocardless mandate | `POST /api/external/v2/gocardless_mandates/{gocardless_mandate_id}/cancellations` | [`PostGocardlessMandateCancellationsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postGocardlessMandateCancellations.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postgocardlessmandatecancellations) |

### QUOTES


**Quotes**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List quotes | `GET /api/external/v2/quotes` | [`ListQuotesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/listQuotes.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/listquotes) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a quote | `GET /api/external/v2/quotes/{id}` | [`GetQuoteWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getQuote.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getquote) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List invoice line sections for a quote | `GET /api/external/v2/quotes/{quote_id}/invoice_line_sections` | [`GetQuoteInvoiceLineSectionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getQuoteInvoiceLineSections.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getquoteinvoicelinesections) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List invoice lines for a quote | `GET /api/external/v2/quotes/{quote_id}/invoice_lines` | [`GetQuoteInvoiceLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getQuoteInvoiceLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getquoteinvoicelines) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List appendices of a quote | `GET /api/external/v2/quotes/{quote_id}/appendices` | [`GetQuoteAppendicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getQuoteAppendices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getquoteappendices) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a quote | `POST /api/external/v2/quotes` | [`PostQuotesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postQuotes.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postquotes) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Upload an appendix for a quote | `POST /api/external/v2/quotes/{quote_id}/appendices` | [`PostQuoteAppendicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postQuoteAppendices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postquoteappendices) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Send a quote by email | `POST /api/external/v2/quotes/{id}/send_by_email` | [`SendByEmailQuoteWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/sendByEmailQuote.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/sendbyemailquote) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a quote | `PUT /api/external/v2/quotes/{id}` | [`UpdateQuoteWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/updateQuote.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updatequote) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update status of a quote | `PUT /api/external/v2/quotes/{id}/update_status` | [`UpdateStatusQuoteWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/updateStatusQuote.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updatestatusquote) |

### Supplier invoices


**Supplier Invoices**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List invoice lines for a supplier invoice | `GET /api/external/v2/supplier_invoices/{supplier_invoice_id}/invoice_lines` | [`GetSupplierInvoiceLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getSupplierInvoiceLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierinvoicelines) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List supplier invoices | `GET /api/external/v2/supplier_invoices` | [`GetSupplierInvoicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getSupplierInvoices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierinvoices) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a supplier invoice | `GET /api/external/v2/supplier_invoices/{id}` | [`GetSupplierInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getSupplierInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierinvoice) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List categories of a supplier invoice | `GET /api/external/v2/supplier_invoices/{supplier_invoice_id}/categories` | [`GetSupplierInvoiceCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getSupplierInvoiceCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierinvoicecategories) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List payments for a supplier invoice | `GET /api/external/v2/supplier_invoices/{supplier_invoice_id}/payments` | [`GetSupplierInvoicePaymentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getSupplierInvoicePayments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierinvoicepayments) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List matched transactions for a supplier invoice | `GET /api/external/v2/supplier_invoices/{supplier_invoice_id}/matched_transactions` | [`GetSupplierInvoiceMatchedTransactionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getSupplierInvoiceMatchedTransactions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierinvoicematchedtransactions) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Import a supplier invoice with a file attached | `POST /api/external/v2/supplier_invoices/import` | [`ImportSupplierInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/importSupplierInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/importsupplierinvoice) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Link a purchase request to a supplier invoice | `POST /api/external/v2/supplier_invoices/{supplier_invoice_id}/linked_purchase_requests` | [`PostSupplierInvoiceLinkedPurchaseRequestsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postSupplierInvoiceLinkedPurchaseRequests.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postsupplierinvoicelinkedpurchaserequests) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Import a supplier e-invoice | `POST /api/external/v2/supplier_invoices/e_invoices/imports` | [`CreateSupplierInvoiceEInvoiceImportWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/createSupplierInvoiceEInvoiceImport.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/createsupplierinvoiceeinvoiceimport) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a supplier invoice | `PUT /api/external/v2/supplier_invoices/{id}` | [`PutSupplierInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putSupplierInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putsupplierinvoice) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Categorize a supplier invoice | `PUT /api/external/v2/supplier_invoices/{supplier_invoice_id}/categories` | [`PutSupplierInvoiceCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putSupplierInvoiceCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putsupplierinvoicecategories) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a supplier invoice payment status | `PUT /api/external/v2/supplier_invoices/{supplier_invoice_id}/payment_status` | [`UpdateSupplierInvoicePaymentStatusWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/updateSupplierInvoicePaymentStatus.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updatesupplierinvoicepaymentstatus) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Validate the accounting of a supplier invoice | `PUT /api/external/v2/supplier_invoices/{id}/validate_accounting` | [`ValidateAccountingSupplierInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/ValidateAccountingSupplierInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/validateaccountingsupplierinvoice) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update e-invoice status for a supplier invoice | `PUT /api/external/v2/supplier_invoices/{supplier_invoice_id}/e_invoice_status` | [`PutSupplierInvoiceEInvoiceStatusWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putSupplierInvoiceEInvoiceStatus.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putsupplierinvoiceeinvoicestatus) |

**Purchase Requests**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List purchase requests | `GET /api/external/v2/purchase_requests` | [`GetPurchaseRequestsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getPurchaseRequests.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getpurchaserequests) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a purchase request | `GET /api/external/v2/purchase_requests/{id}` | [`GetPurchaseRequestWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getPurchaseRequest.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getpurchaserequest) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Import a purchase order. | `POST /api/external/v2/purchase_requests/imports` | [`CreatePurchaseRequestImportWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/createPurchaseRequestImport.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/createpurchaserequestimport) |

**Suppliers**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List suppliers | `GET /api/external/v2/suppliers` | [`GetSuppliersWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getSuppliers.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsuppliers) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a supplier | `GET /api/external/v2/suppliers/{id}` | [`GetSupplierWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getSupplier.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplier) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a Supplier | `POST /api/external/v2/suppliers` | [`PostSupplierWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postSupplier.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postsupplier) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a supplier | `PUT /api/external/v2/suppliers/{id}` | [`PutSupplierWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putSupplier.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putsupplier) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List categories of a supplier | `GET /api/external/v2/suppliers/{supplier_id}/categories` | [`GetSupplierCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getSupplierCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsuppliercategories) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Categorize a supplier | `PUT /api/external/v2/suppliers/{supplier_id}/categories` | [`PutSupplierCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putSupplierCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putsuppliercategories) |

### Transactions


**Bank accounts**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List bank establishments | `GET /api/external/v2/bank_establishments` | [`GetBankEstablishmentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getBankEstablishments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbankestablishments) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List bank accounts | `GET /api/external/v2/bank_accounts` | [`GetBankAccountsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getBankAccounts.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbankaccounts) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a bank account | `GET /api/external/v2/bank_accounts/{id}` | [`GetBankAccountWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getBankAccount.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbankaccount) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a bank account | `POST /api/external/v2/bank_accounts` | [`PostBankAccountWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postBankAccount.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postbankaccount) |

**Transactions**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List transactions | `GET /api/external/v2/transactions` | [`GetTransactionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getTransactions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/gettransactions) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Retrieve a transaction | `GET /api/external/v2/transactions/{id}` | [`GetTransactionWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getTransaction.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/gettransaction) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List invoices matched to a bank transaction | `GET /api/external/v2/transactions/{transaction_id}/matched_invoices` | [`GetTransactionMatchedInvoicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getTransactionMatchedInvoices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/gettransactionmatchedinvoices) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List categories of a bank transaction | `GET /api/external/v2/transactions/{transaction_id}/categories` | [`GetTransactionCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getTransactionCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/gettransactioncategories) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a transaction | `POST /api/external/v2/transactions` | [`CreateTransactionWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/createTransaction.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/createtransaction) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Match a transaction to a customer invoice | `POST /api/external/v2/customer_invoices/{customer_invoice_id}/matched_transactions` | [`PostCustomerInvoiceMatchedTransactionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postCustomerInvoiceMatchedTransactions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcustomerinvoicematchedtransactions) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Match a transaction to a supplier invoice | `POST /api/external/v2/supplier_invoices/{supplier_invoice_id}/matched_transactions` | [`PostSupplierInvoiceMatchedTransactionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postSupplierInvoiceMatchedTransactions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postsupplierinvoicematchedtransactions) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Categorize a bank transaction | `PUT /api/external/v2/transactions/{transaction_id}/categories` | [`PutTransactionCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putTransactionCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/puttransactioncategories) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a transaction | `PUT /api/external/v2/transactions/{id}` | [`UpdateTransactionWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/updateTransaction.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updatetransaction) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Unmatch a transaction to a customer invoice | `DELETE /api/external/v2/customer_invoices/{customer_invoice_id}/matched_transactions/{id}` | [`DeleteCustomerInvoiceMatchedTransactionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/deleteCustomerInvoiceMatchedTransactions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/deletecustomerinvoicematchedtransactions) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Unmatch a transaction to a supplier invoice | `DELETE /api/external/v2/supplier_invoices/{supplier_invoice_id}/matched_transactions/{id}` | [`DeleteSupplierInvoiceMatchedTransactionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/deleteSupplierInvoiceMatchedTransactions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/deletesupplierinvoicematchedtransactions) |

### Users


**Users**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | User Profile | `GET /api/external/v2/me` | [`GetMeWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getMe.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getme) |

### PA Registrations


**PA Registrations**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List PA Registrations | `GET /api/external/v2/pa_registrations` | [`GetPaRegistrationsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getPaRegistrations.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getparegistrations) |

### Webhooks


**Webhook Subscriptions**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Get a webhook subscription | `GET /api/external/v2/webhook_subscriptions/{id}` | [`GetWebhookSubscriptionWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getWebhookSubscription.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getwebhooksubscription) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Update a webhook subscription | `PUT /api/external/v2/webhook_subscriptions/{id}` | [`PutWebhookSubscriptionWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/putWebhookSubscription.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putwebhooksubscription) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Delete a webhook subscription | `DELETE /api/external/v2/webhook_subscriptions/{id}` | [`DeleteWebhookSubscriptionWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/deleteWebhookSubscription.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/deletewebhooksubscription) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List webhook subscriptions | `GET /api/external/v2/webhook_subscriptions` | [`GetWebhookSubscriptionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getWebhookSubscriptions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getwebhooksubscriptions) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Create a webhook subscription | `POST /api/external/v2/webhook_subscriptions` | [`PostWebhookSubscriptionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postWebhookSubscriptions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postwebhooksubscriptions) |

**Webhook Events**

- [supplier_invoice.e_invoicing_received](https://pennylane.readme.io/reference/supplier_invoicee_invoicing_received) — événement reçu, hors décompte des endpoints HTTP ; prise en charge du récepteur non évaluée ici.
- [customer_invoice.e_invoicing_status_updated](https://pennylane.readme.io/reference/customer_invoicee_invoicing_status_updated) — événement reçu, hors décompte des endpoints HTTP ; prise en charge du récepteur non évaluée ici.
- [dms_file.created](https://pennylane.readme.io/reference/dms_filecreated) — événement reçu, hors décompte des endpoints HTTP ; prise en charge du récepteur non évaluée ici.

### Company V2


**Customer Invoices**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List installments for a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/installments` | [`GetCustomerInvoiceInstallmentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerInvoiceInstallments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoiceinstallments) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Mark a customer invoice installment as paid | `PUT /api/external/v2/customer_invoices/{customer_invoice_id}/installments/{id}/mark_as_paid` | [`MarkAsPaidCustomerInvoiceInstallmentWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/markAsPaidCustomerInvoiceInstallment.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/markaspaidcustomerinvoiceinstallment) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List comments of a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/comments` | [`GetCustomerInvoiceCommentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getCustomerInvoiceComments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoicecomments) |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | Add a comment to a customer invoice | `POST /api/external/v2/customer_invoices/{customer_invoice_id}/comments` | [`PostCustomerInvoiceCommentWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/postCustomerInvoiceComment.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcustomerinvoicecomment) |

**Billing email templates**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle |
| --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ⚪ non vérifiée | ⚪ non testée | List billing email templates | `GET /api/external/v2/billing_email_templates` | [`GetBillingEmailTemplatesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/a90a8fda3835c9b1d102f23102a29dd7cec46bc5/docs/endpoints/getBillingEmailTemplates.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbillingemailtemplates) |

## Objectif pour valider les endpoints

### 1. Vérifier la conformité documentaire — sans sandbox

Comparer chaque opération avec une version datée de la documentation officielle : verbe et chemin, paramètres et encodage, champs obligatoires ou facultatifs, types, nullabilité, unions, formats JSON/multipart, réponses et erreurs, pagination et scopes. Corriger les écarts constatés et ajouter les tests ciblés nécessaires. Passer **Conformité documentaire** à ✅ seulement après ces contrôles. La présence d’un endpoint et un simple HTTP 200 ne suffisent pas.

### 2. Valider les échanges — avec sandbox

Commencer par `GET /me` pour vérifier l’identité de la société de test et l’authentification. Exécuter ensuite avec le SDK des scénarios reproductibles : création puis relecture, modification, pagination, téléversement et décodage des réponses, ainsi que des erreurs contrôlées pertinentes. Conserver pour chaque scénario la date, le commit, les opérations exercées, les résultats attendus et observés, sans publier de secret.

Premier parcours prioritaire : **créer un client → enregistrer un mandat de test → téléverser et importer une facture → relire son état → vérifier un règlement partiel puis complet si l’environnement le permet**. Le succès de l’enregistrement d’un mandat ne valide ni un prélèvement bancaire réel ni toute la chaîne d’encaissement.

Étendre ensuite aux autres familles de l’API. Les fonctions dépendant de GoCardless, du Pro Account, de la PA ou d’autres services devront être vérifiées selon les capacités effectivement disponibles dans la sandbox. Un blocage d’environnement doit rester visible ; il ne faut pas passer artificiellement tous les endpoints au vert.

### Préparer une sandbox

Pennylane décrit pour les comptes entreprise le parcours **profil → Test environment → Create my sandbox**. Créer un token Company dans cette société de test avec les scopes nécessaires aux scénarios retenus, puis configurer les informations de société et la numérotation pour les essais de facturation. Utiliser des données fictives et mettre le token à disposition dans un fichier local privé ou une variable d’environnement, jamais dans le wiki.

Source : [Introduction to the Pennylane API — création et configuration de la sandbox](https://pennylane.readme.io/docs/getting-started). La disponibilité des services externes et des moyens de paiement de test reste à vérifier dans le compte créé.

## Actualiser ce tableau

1. Relire l’index officiel et conserver ses intitulés, rubriques et ordre ; ajouter toute nouvelle route, même absente du SDK.
2. Mettre à jour chaque colonne indépendamment, en précisant tout manque ou écart concret et les preuves de validation. Une vérification non réalisée reste ⚪.
3. Exécuter `go test ./...`, mettre à jour la date, le commit et les compteurs. Suivre la [procédure de régénération du SDK](https://github.com/ritoon/sdk-pennylane/blob/main/docs/generation.md) si le contrat change.

Ce tableau est un instantané manuel, pas une surveillance automatique du portail Pennylane.
