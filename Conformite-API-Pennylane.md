# Conformité de l’implémentation à la documentation Pennylane

**Couverture SDK : ✅ présent · 🟡 incomplet (manque identifié) · ❌ absent**

**Conformité documentaire : ✅ vérifiée · 🟡 écart identifié · ⚪ non vérifiée**

**Validation sandbox : ✅ scénario validé · 🟡 échec ou limitation identifié · ⚪ non testée**

État au **24 novembre 2026**, pour la **Company API v2**, sur le [commit `cf0eef41b2f0`](https://github.com/ritoon/sdk-pennylane/commit/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb). Les API Firm et Firm Group distinctes ne font pas partie de ce SDK.

Les rubriques, l’ordre et les noms anglais ci-dessous reproduisent l’[index officiel Pennylane](https://pennylane.readme.io/llms.txt) consulté à cette date. Aucun tri alphabétique ni traduction des intitulés n’est appliqué. Les chemins HTTP et méthodes Go proviennent du contrat embarqué ; le lien officiel permet de consulter le contrat publié.

## Suivi des corrections

- **[PR #9](https://github.com/ritoon/sdk-pennylane/pull/9) fusionnée** : descriptions et exemples officiels actualisés, sans modification fonctionnelle. CI Go 1.24.x et stable réussie.
- **[PR #10](https://github.com/ritoon/sdk-pennylane/pull/10) fusionnée** : les 25 couvertures incomplètes et les contraintes de format restantes sont corrigées sur `main`. La PR consigne une comparaison de 186 contrats sans écart, 233 contrôles JSON réussis, les tests avec détection de concurrence et les seuils de couverture respectés. Aucun test sandbox.
- **Le tableau décrit `main` après #10** : **186 conformités vérifiées, aucun écart identifié et aucune couverture incomplète**. Après fusion, les 28 endpoints auparavant signalés ont été comparés à nouveau aux fiches officielles téléchargées le 24 novembre 2026 : aucun écart après résolution des références et normalisation des `allOf` primitifs, descriptions et exemples inclus. `go test ./...` a réussi sur les quatre paquets.

## Résultat de la vérification

| Contrôle | Résultat |
| --- | --- |
| Endpoints HTTP de l’index officiel | 186 |
| Endpoints présents dans le SDK | 186 / 186 |
| Endpoints absents | 0 |
| Tests de contrat HTTP par opération | 186 / 186 réussis |
| Suite `go test ./...` | Réussie : SDK, exemples, générateur de documentation et générateur de contrat |
| Comparaison des schémas officiels actuels | 186 / 186 comparés dans #10 sans écart ; 28 / 28 anciens écarts recontrôlés après fusion, sans différence |
| Audit des unions de requête Go | 17 opérations corrigées ; tests de régression des variantes JSON réussis |
| Conformité documentaire | 186 vérifiées ; aucun écart identifié |
| Couverture des types du SDK | 186 présentes sans manque identifié ; aucune opération incomplète ou absente |
| Validation sur l’API Pennylane réelle | Non réalisée |

**Audit documentaire réalisé sur les 186 endpoints le 24 novembre 2026.** Les 189 fiches officielles ont été téléchargées (186 endpoints et 3 événements). Les schémas ont été comparés au contrat embarqué, les types Go inspectés et les échanges JSON exercés localement avec un transport HTTP simulé. Résultat initial : **151 opérations vérifiées et 35 avec un écart précis**. La PR #9 a résolu les sept cas qui avaient seulement une documentation locale à actualiser. La PR #10 a résolu les 28 autres sur `main` ; le contrôle après fusion confirme leur alignement avec les fiches officielles. Aucun appel métier à Pennylane n’a été effectué.

Les écarts documentaires incluent aussi les nouvelles descriptions de comportement : une structure JSON inchangée ne suffit pas si le contrat local omet une information importante. Les 25 anciennes couvertures « incomplètes » correspondaient à des champs manquants ou à des unions non sérialisables ; les trois autres opérations avec écarts structurels portaient sur des contraintes de format absentes du contrat local. Ces écarts sont désormais corrigés.

## Signification des colonnes

- **Couverture SDK** : présence de la méthode et des types associés dans le SDK. ✅ présent ne certifie pas à lui seul la conformité de tous les champs. 🟡 incomplet exige un manque concret documenté ; ❌ absent signifie qu’aucune opération correspondante n’existe.
- **Conformité documentaire** : comparaison datée entre la documentation officielle et les paramètres, corps et réponses implémentés. ✅ vérifiée exige une comparaison terminée et les tests correspondants réussis ; 🟡 écart identifié doit préciser l’écart ; ⚪ non vérifiée indique un contrôle restant à effectuer.
- **Validation sandbox** : exécution d’un scénario contre Pennylane avec des données de test. ✅ scénario validé doit être accompagné d’une preuve datée et de son périmètre. Cela ne signifie pas que toutes les variantes métier sont validées. Une fonction indisponible dans la sandbox est signalée comme limitation de l’environnement, pas comme défaut du SDK.

Les erreurs d’accès rencontrées pendant la première vérification ont été résolues : aucune fiche d’endpoint ne reste inaccessible pour cet audit.

La colonne **Implémentation / preuve** donne la méthode Go et sa fiche de contrat versionnée. « Test OK » désigne le sous-test `TestOperationHTTPContracts/<operationId>`. Il vérifie notamment méthode et chemin HTTP, contexte société, présence des paramètres de requête obligatoires, type de contenu, transport multipart et décodage des statuts déclarés. Ses réponses synthétiques ne valident pas tous les champs, unions, contraintes ou règles métier. L’audit initial conservé ci-dessous avait reproduit des pertes de champs et des erreurs d’union que ces tests ne détectaient pas.

Preuves : [contrat OpenAPI embarqué](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/internal/spec/company.json), [tests de contrat](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/contract_test.go), [client généré](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/api.gen.go), [adaptateurs multipart](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/multipart.go).

## Tableau des endpoints


### Accounting


**Journals**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List journals | `GET /api/external/v2/journals` | [`GetJournalsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getJournals.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getjournals) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a journal | `GET /api/external/v2/journals/{id}` | [`GetJournalWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getJournal.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getjournal) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a journal | `POST /api/external/v2/journals` | [`PostJournalsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postJournals.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postjournals) | Aucun écart dans le périmètre vérifié |

**Ledger Accounts**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List Ledger Accounts | `GET /api/external/v2/ledger_accounts` | [`GetLedgerAccountsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getLedgerAccounts.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgeraccounts) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get a ledger account | `GET /api/external/v2/ledger_accounts/{id}` | [`GetLedgerAccountWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getLedgerAccount.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgeraccount) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a ledger account | `POST /api/external/v2/ledger_accounts` | [`PostLedgerAccountsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postLedgerAccounts.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postledgeraccounts) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a ledger account | `PUT /api/external/v2/ledger_accounts/{id}` | [`UpdateLedgerAccountWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/updateLedgerAccount.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updateledgeraccount) | Aucun écart dans le périmètre vérifié |

**Ledger Attachments**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Upload a file | `POST /api/external/v2/ledger_attachments` | [`PostLedgerAttachmentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postLedgerAttachments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postledgerattachments) | Aucun écart dans le périmètre vérifié |

**Ledger Entries**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List Ledger Entries | `GET /api/external/v2/ledger_entries` | [`GetLedgerEntriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getLedgerEntries.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentries) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List ledger entry lines of a Ledger Entry | `GET /api/external/v2/ledger_entries/{ledger_entry_id}/ledger_entry_lines` | [`GetLedgerEntriesLedgerEntryLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getLedgerEntriesLedgerEntryLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentriesledgerentrylines) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a Ledger entry | `GET /api/external/v2/ledger_entries/{id}` | [`GetLedgerEntryWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getLedgerEntry.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentry) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a ledger entry | `POST /api/external/v2/ledger_entries` | [`PostLedgerEntriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postLedgerEntries.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postledgerentries) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a ledger entry | `PUT /api/external/v2/ledger_entries/{id}` | [`PutLedgerEntriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putLedgerEntries.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putledgerentries) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List DMS files of a Ledger Entry | `GET /api/external/v2/ledger_entries/{ledger_entry_id}/dms_files` | [`GetLedgerEntriesDmsFilesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getLedgerEntriesDmsFiles.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentriesdmsfiles) | Aucun écart dans le périmètre vérifié |

**Ledger Entry Lines**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List ledger entry lines | `GET /api/external/v2/ledger_entry_lines` | [`GetLedgerEntryLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getLedgerEntryLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentrylines) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a Ledger entry line | `GET /api/external/v2/ledger_entry_lines/{id}` | [`GetLedgerEntryLineWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getLedgerEntryLine.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentryline) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List ledger entry lines lettered to a given ledger entry line | `GET /api/external/v2/ledger_entry_lines/{ledger_entry_line_id}/lettered_ledger_entry_lines` | [`GetLedgerEntryLinesLetteredLedgerEntryLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getLedgerEntryLinesLetteredLedgerEntryLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentrylinesletteredledgerentrylines) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List categories of a Ledger Entry line | `GET /api/external/v2/ledger_entry_lines/{ledger_entry_line_id}/categories` | [`GetLedgerEntryLinesCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getLedgerEntryLinesCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentrylinescategories) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Link Analytical Categories to a Ledger Entry line | `PUT /api/external/v2/ledger_entry_lines/{ledger_entry_line_id}/categories` | [`PutLedgerEntryLinesCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putLedgerEntryLinesCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putledgerentrylinescategories) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Letter ledger entry lines | `POST /api/external/v2/ledger_entry_lines/lettering` | [`PostLedgerEntryLinesLetterWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postLedgerEntryLinesLetter.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postledgerentrylinesletter) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Unletter ledger entry lines | `DELETE /api/external/v2/ledger_entry_lines/lettering` | [`DeleteLedgerEntryLinesUnletterWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/deleteLedgerEntryLinesUnletter.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/deleteledgerentrylinesunletter) | Aucun écart dans le périmètre vérifié |

**Trial balance**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get the trial balance | `GET /api/external/v2/trial_balance` | [`GetTrialBalanceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getTrialBalance.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/gettrialbalance) | Aucun écart dans le périmètre vérifié |

**Fiscal years**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List Company's Fiscal Years | `GET /api/external/v2/fiscal_years` | [`CompanyFiscalYearsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/company-fiscal-years.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/company-fiscal-years) | Aucun écart dans le périmètre vérifié |

### Accounting exports


**Exports**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create an Analytical General Ledger export | `POST /api/external/v2/exports/analytical_general_ledgers` | [`ExportAnalyticalGeneralLedgerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/exportAnalyticalGeneralLedger.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/exportanalyticalgeneralledger) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve an Analytical General Ledger export | `GET /api/external/v2/exports/analytical_general_ledgers/{id}` | [`GetAnalyticalGeneralLedgerExportWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getAnalyticalGeneralLedgerExport.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getanalyticalgeneralledgerexport) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a General Ledger export | `POST /api/external/v2/exports/general_ledgers` | [`ExportGeneralLedgerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/exportGeneralLedger.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/exportgeneralledger) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a General Ledger export | `GET /api/external/v2/exports/general_ledgers/{id}` | [`GetGeneralLedgerExportWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getGeneralLedgerExport.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getgeneralledgerexport) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a FEC export | `POST /api/external/v2/exports/fecs` | [`ExportFecWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/exportFec.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/exportfec) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a FEC export | `GET /api/external/v2/exports/fecs/{id}` | [`GetFecExportWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getFecExport.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getfecexport) | Aucun écart dans le périmètre vérifié |

### Analytics


**Category Groups**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List category groups | `GET /api/external/v2/category_groups` | [`GetCategoryGroupsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCategoryGroups.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcategorygroups) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a category group | `GET /api/external/v2/category_groups/{id}` | [`GetCategoryGroupWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCategoryGroup.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcategorygroup) | Aucun écart dans le périmètre vérifié |

**Categories**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List categories of a category group | `GET /api/external/v2/category_groups/{category_group_id}/categories` | [`GetCategoryGroupCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCategoryGroupCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcategorygroupcategories) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List categories | `GET /api/external/v2/categories` | [`GetCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcategories) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a category | `GET /api/external/v2/categories/{id}` | [`GetCategoryWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCategory.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcategory) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a category | `POST /api/external/v2/categories` | [`PostCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcategories) | [union Go](#ecart-postcategories)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a category | `PUT /api/external/v2/categories/{id}` | [`UpdateCategoryWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/updateCategory.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updatecategory) | Aucun écart dans le périmètre vérifié |

### Billing Subscriptions


**Billing Subscriptions**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List billing subscriptions | `GET /api/external/v2/billing_subscriptions` | [`GetBillingSubscriptionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getBillingSubscriptions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbillingsubscriptions) | [schéma](#ecart-getbillingsubscriptions)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get a billing subscription | `GET /api/external/v2/billing_subscriptions/{id}` | [`GetBillingSubscriptionWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getBillingSubscription.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbillingsubscription) | [schéma](#ecart-getbillingsubscription)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a billing subscription | `POST /api/external/v2/billing_subscriptions` | [`PostBillingSubscriptionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postBillingSubscriptions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postbillingsubscriptions) | [schéma, union Go](#ecart-postbillingsubscriptions)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a billing subscription | `PUT /api/external/v2/billing_subscriptions/{id}` | [`PutBillingSubscriptionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putBillingSubscriptions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putbillingsubscriptions) | [schéma, union Go](#ecart-putbillingsubscriptions)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List invoice lines for a billing subscription | `GET /api/external/v2/billing_subscriptions/{billing_subscription_id}/invoice_lines` | [`GetBillingSubscriptionInvoiceLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getBillingSubscriptionInvoiceLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbillingsubscriptioninvoicelines) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List the invoice line sections of a billing subscription | `GET /api/external/v2/billing_subscriptions/{billing_subscription_id}/invoice_line_sections` | [`GetBillingSubscriptionInvoiceLineSectionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getBillingSubscriptionInvoiceLineSections.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbillingsubscriptioninvoicelinesections) | Aucun écart dans le périmètre vérifié |

### Changelogs


**Changelogs**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get customer invoices changes events | `GET /api/external/v2/changelogs/customer_invoices` | [`GetCustomerInvoicesChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerInvoicesChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoiceschanges) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get supplier invoices changes events | `GET /api/external/v2/changelogs/supplier_invoices` | [`GetSupplierInvoicesChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getSupplierInvoicesChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierinvoiceschanges) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get customer changes events | `GET /api/external/v2/changelogs/customers` | [`GetCustomerChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerchanges) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get supplier changes events | `GET /api/external/v2/changelogs/suppliers` | [`GetSupplierChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getSupplierChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierchanges) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get product change events | `GET /api/external/v2/changelogs/products` | [`GetProductChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getProductChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getproductchanges) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get ledger entry line change events | `GET /api/external/v2/changelogs/ledger_entry_lines` | [`GetLedgerEntryLineChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getLedgerEntryLineChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentrylinechanges) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get transaction change events | `GET /api/external/v2/changelogs/transactions` | [`GetTransactionChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getTransactionChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/gettransactionchanges) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get quotes changes events | `GET /api/external/v2/changelogs/quotes` | [`GetQuoteChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getQuoteChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getquotechanges) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get ledger entry change events | `GET /api/external/v2/changelogs/ledger_entries` | [`GetLedgerEntriesChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getLedgerEntriesChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentrieschanges) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get ledger entry line category change events | `GET /api/external/v2/changelogs/ledger_entry_lines_categories` | [`GetLedgerEntryLinesCategoryChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getLedgerEntryLinesCategoryChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentrylinescategorychanges) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get ledger entry category change events | `GET /api/external/v2/changelogs/ledger_entries_categories` | [`GetLedgerEntriesCategoryChangesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getLedgerEntriesCategoryChanges.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getledgerentriescategorychanges) | Aucun écart dans le périmètre vérifié |

### COMMERCIAL DOCUMENTS


**Commercial Documents**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List commercial documents | `GET /api/external/v2/commercial_documents` | [`ListCommercialDocumentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/listCommercialDocuments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/listcommercialdocuments) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a commercial document | `PUT /api/external/v2/commercial_documents/{id}` | [`UpdateCommercialDocumentWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/updateCommercialDocument.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updatecommercialdocument) | [schéma, union Go](#ecart-updatecommercialdocument)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a commercial document | `GET /api/external/v2/commercial_documents/{id}` | [`GetCommercialDocumentWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCommercialDocument.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcommercialdocument) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List invoice line sections for a commercial document | `GET /api/external/v2/commercial_documents/{commercial_document_id}/invoice_line_sections` | [`GetCommercialDocumentInvoiceLineSectionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCommercialDocumentInvoiceLineSections.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcommercialdocumentinvoicelinesections) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List invoice lines for a commercial document | `GET /api/external/v2/commercial_documents/{commercial_document_id}/invoice_lines` | [`GetCommercialDocumentInvoiceLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCommercialDocumentInvoiceLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcommercialdocumentinvoicelines) | [schéma](#ecart-getcommercialdocumentinvoicelines)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List appendices of a commercial document | `GET /api/external/v2/commercial_documents/{commercial_document_id}/appendices` | [`GetCommercialDocumentAppendicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCommercialDocumentAppendices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcommercialdocumentappendices) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a commercial document | `POST /api/external/v2/commercial_documents` | [`PostCommercialDocumentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postCommercialDocuments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcommercialdocuments) | [schéma, union Go](#ecart-postcommercialdocuments)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Upload an appendix for a commercial document | `POST /api/external/v2/commercial_documents/{commercial_document_id}/appendices` | [`PostCommercialDocumentAppendicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postCommercialDocumentAppendices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcommercialdocumentappendices) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Send a commercial document by email | `POST /api/external/v2/commercial_documents/{id}/send_by_email` | [`SendByEmailCommercialDocumentWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/sendByEmailCommercialDocument.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/sendbyemailcommercialdocument) | Aucun écart dans le périmètre vérifié |

**Category Groups**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a category group | `POST /api/external/v2/category_groups` | [`PostCategoryGroupsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postCategoryGroups.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcategorygroups) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a category group | `PUT /api/external/v2/category_groups/{id}` | [`PutCategoryGroupWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putCategoryGroup.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putcategorygroup) | Aucun écart dans le périmètre vérifié |

### COMPANY


**Company**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Company features | `GET /api/external/v2/company/features` | [`GetCompanyFeaturesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCompanyFeatures.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcompanyfeatures) | Aucun écart dans le périmètre vérifié |

### Customer Invoices


**Customer Invoices**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List customer invoices | `GET /api/external/v2/customer_invoices` | [`GetCustomerInvoicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerInvoices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoices) | [schéma](#ecart-getcustomerinvoices)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List invoice line sections for a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/invoice_line_sections` | [`GetCustomerInvoiceInvoiceLineSectionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerInvoiceInvoiceLineSections.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoiceinvoicelinesections) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List invoice lines for a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/invoice_lines` | [`GetCustomerInvoiceInvoiceLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerInvoiceInvoiceLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoiceinvoicelines) | [schéma](#ecart-getcustomerinvoiceinvoicelines)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List payments for a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/payments` | [`GetCustomerInvoicePaymentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerInvoicePayments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoicepayments) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List matched transactions for a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/matched_transactions` | [`GetCustomerInvoiceMatchedTransactionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerInvoiceMatchedTransactions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoicematchedtransactions) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List appendices of a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/appendices` | [`GetCustomerInvoiceAppendicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerInvoiceAppendices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoiceappendices) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List categories of a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/categories` | [`GetCustomerInvoiceCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerInvoiceCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoicecategories) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a customer invoice | `GET /api/external/v2/customer_invoices/{id}` | [`GetCustomerInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoice) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Upload an appendix for a customer invoice | `POST /api/external/v2/customer_invoices/{customer_invoice_id}/appendices` | [`PostCustomerInvoiceAppendicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postCustomerInvoiceAppendices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcustomerinvoiceappendices) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Send a customer invoice by email | `POST /api/external/v2/customer_invoices/{id}/send_by_email` | [`SendByEmailCustomerInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/sendByEmailCustomerInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/sendbyemailcustomerinvoice) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a customer invoice | `POST /api/external/v2/customer_invoices` | [`PostCustomerInvoicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postCustomerInvoices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcustomerinvoices) | [union Go](#ecart-postcustomerinvoices)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Import an invoice with file attached | `POST /api/external/v2/customer_invoices/import` | [`ImportCustomerInvoicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/importCustomerInvoices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/importcustomerinvoices) | [union Go](#ecart-importcustomerinvoices)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Link a credit note to a customer invoice | `POST /api/external/v2/customer_invoices/{id}/link_credit_note` | [`LinkCreditNoteWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/linkCreditNote.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/linkcreditnote) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a customer invoice from a quote | `POST /api/external/v2/customer_invoices/create_from_quote` | [`CreateCustomerInvoiceFromQuoteWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/createCustomerInvoiceFromQuote.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/createcustomerinvoicefromquote) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Import a customer e-invoice | `POST /api/external/v2/customer_invoices/e_invoices/imports` | [`CreateCustomerInvoiceEInvoiceImportWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/createCustomerInvoiceEInvoiceImport.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/createcustomerinvoiceeinvoiceimport) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Send a customer e-invoice to PA | `POST /api/external/v2/customer_invoices/{id}/send_to_pa` | [`SendToPaCustomerInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/sendToPaCustomerInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/sendtopacustomerinvoice) | Documentation corrigée par [#9](https://github.com/ritoon/sdk-pennylane/pull/9) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a customer invoice | `PUT /api/external/v2/customer_invoices/{id}` | [`UpdateCustomerInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/updateCustomerInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updatecustomerinvoice) | [union Go](#ecart-updatecustomerinvoice)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Mark a customer invoice as paid | `PUT /api/external/v2/customer_invoices/{id}/mark_as_paid` | [`MarkAsPaidCustomerInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/markAsPaidCustomerInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/markaspaidcustomerinvoice) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Categorize a customer invoice | `PUT /api/external/v2/customer_invoices/{customer_invoice_id}/categories` | [`PutCustomerInvoiceCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putCustomerInvoiceCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putcustomerinvoicecategories) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update an Imported customer invoice | `PUT /api/external/v2/customer_invoices/{id}/update_imported` | [`UpdateImportedCustomerInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/updateImportedCustomerInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updateimportedcustomerinvoice) | [union Go](#ecart-updateimportedcustomerinvoice)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Turn the draft invoice into a finalized invoice. | `PUT /api/external/v2/customer_invoices/{id}/finalize` | [`FinalizeCustomerInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/finalizeCustomerInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/finalizecustomerinvoice) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Delete draft invoice | `DELETE /api/external/v2/customer_invoices/{id}` | [`DeleteCustomerInvoicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/deleteCustomerInvoices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/deletecustomerinvoices) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List custom header fields for a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/custom_header_fields` | [`GetCustomerInvoiceCustomHeaderFieldsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerInvoiceCustomHeaderFields.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoicecustomheaderfields) | Aucun écart dans le périmètre vérifié |

**Products**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List products | `GET /api/external/v2/products` | [`GetProductsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getProducts.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getproducts) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a product | `GET /api/external/v2/products/{id}` | [`GetProductWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getProduct.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getproduct) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a product | `POST /api/external/v2/products` | [`PostProductsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postProducts.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postproducts-1) | [schéma, union Go](#ecart-postproducts)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a product | `PUT /api/external/v2/products/{id}` | [`PutProductWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putProduct.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putproduct) | [schéma, union Go](#ecart-putproduct)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |

**Customer Invoice Templates**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List customer invoice templates | `GET /api/external/v2/customer_invoice_templates` | [`GetCustomerInvoiceTemplatesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerInvoiceTemplates.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoicetemplates) | Aucun écart dans le périmètre vérifié |

**Customers**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Delete a contact of a customer | `DELETE /api/external/v2/customers/{customer_id}/contacts/{id}` | [`DeleteCustomerContactWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/deleteCustomerContact.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/deletecustomercontact) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a contact of a customer | `PUT /api/external/v2/customers/{customer_id}/contacts/{id}` | [`PutCustomerContactWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putCustomerContact.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putcustomercontact) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a contact of a customer | `POST /api/external/v2/customers/{customer_id}/contacts` | [`PostCustomerContactWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postCustomerContact.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcustomercontact) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a contact of a customer | `GET /api/external/v2/customers/{customer_id}/contacts/{id}` | [`GetCustomerContactWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerContact.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomercontact) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List contacts of a customer | `GET /api/external/v2/customers/{customer_id}/contacts` | [`GetCustomerContactsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerContacts.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomercontacts) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a company customer | `GET /api/external/v2/company_customers/{id}` | [`GetCompanyCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCompanyCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcompanycustomer) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve an individual customer | `GET /api/external/v2/individual_customers/{id}` | [`GetIndividualCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getIndividualCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getindividualcustomer) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List customers (company and individual) | `GET /api/external/v2/customers` | [`GetCustomersWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomers.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomers) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a customer | `GET /api/external/v2/customers/{id}` | [`GetCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomer) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List eligible electronic billing addresses for a customer | `GET /api/external/v2/customers/{customer_id}/electronic_billing_addresses` | [`GetCustomerElectronicBillingAddressesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerElectronicBillingAddresses.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerelectronicbillingaddresses) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a customer (company or individual) | `POST /api/external/v2/customers` | [`PostCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcustomer) | [union Go](#ecart-postcustomer)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a company customer | `POST /api/external/v2/company_customers` | [`PostCompanyCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postCompanyCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcompanycustomer) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create an individual customer | `POST /api/external/v2/individual_customers` | [`PostIndividualCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postIndividualCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postindividualcustomer) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a customer (company or individual) | `PUT /api/external/v2/customers/{id}` | [`PutCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putcustomer) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a company customer | `PUT /api/external/v2/company_customers/{id}` | [`PutCompanyCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putCompanyCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putcompanycustomer) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update an individual customer | `PUT /api/external/v2/individual_customers/{id}` | [`PutIndividualCustomerWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putIndividualCustomer.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putindividualcustomer) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List categories of a customer | `GET /api/external/v2/customers/{customer_id}/categories` | [`GetCustomerCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomercategories) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Categorize a customer | `PUT /api/external/v2/customers/{customer_id}/categories` | [`PutCustomerCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putCustomerCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putcustomercategories) | Aucun écart dans le périmètre vérifié |

### File upload


**File Attachments**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Upload a file | `POST /api/external/v2/file_attachments` | [`PostFileAttachmentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postFileAttachments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postfileattachments) | [schéma](#ecart-postfileattachments)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |

### Mandates


**Mandates**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a SEPA mandate | `POST /api/external/v2/sepa_mandates` | [`PostSepaMandatesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postSepaMandates.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postsepamandates) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List SEPA mandates | `GET /api/external/v2/sepa_mandates` | [`GetSepaMandatesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getSepaMandates.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsepamandates) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get a SEPA mandate | `GET /api/external/v2/sepa_mandates/{id}` | [`GetSepaMandateWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getSepaMandate.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsepamandate) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List mandate migration candidates | `GET /api/external/v2/pro_account/mandate_migrations` | [`GetProAccountMandateMigrationsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getProAccountMandateMigrations.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getproaccountmandatemigrations) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Send a Pro Account SEPA mandate request | `POST /api/external/v2/pro_account/mandate_requests` | [`PostProAccountMandateMailRequestsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postProAccountMandateMailRequests.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postproaccountmandatemailrequests) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Migrate a mandate to Pro Account | `POST /api/external/v2/pro_account/mandate_migrations` | [`PostProAccountMandateMigrationsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postProAccountMandateMigrations.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postproaccountmandatemigrations) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a SEPA mandate | `PUT /api/external/v2/sepa_mandates/{id}` | [`PutSepaMandateWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putSepaMandate.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putsepamandate) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List Pro Account payment mandates | `GET /api/external/v2/pro_account/mandates` | [`GetProAccountMandatesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getProAccountMandates.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getproaccountmandates) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Delete a SEPA mandate | `DELETE /api/external/v2/sepa_mandates/{id}` | [`DeleteSepaMandateWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/deleteSepaMandate.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/deletesepamandate) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List gocardless mandates | `GET /api/external/v2/gocardless_mandates` | [`GetGocardlessMandatesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getGocardlessMandates.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getgocardlessmandates) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get a Gocardless mandate | `GET /api/external/v2/gocardless_mandates/{id}` | [`GetGocardlessMandateWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getGocardlessMandate.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getgocardlessmandate) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Send a GoCardless mandate email request | `POST /api/external/v2/gocardless_mandates/mail_requests` | [`PostGocardlessMandateMailRequestsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postGocardlessMandateMailRequests.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postgocardlessmandatemailrequests) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Associate a GoCardless mandate to a customer | `POST /api/external/v2/gocardless_mandates/{gocardless_mandate_id}/associations` | [`PostGocardlessMandateAssociationsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postGocardlessMandateAssociations.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postgocardlessmandateassociations) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Cancel a Gocardless mandate | `POST /api/external/v2/gocardless_mandates/{gocardless_mandate_id}/cancellations` | [`PostGocardlessMandateCancellationsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postGocardlessMandateCancellations.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postgocardlessmandatecancellations) | Aucun écart dans le périmètre vérifié |

### QUOTES


**Quotes**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List quotes | `GET /api/external/v2/quotes` | [`ListQuotesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/listQuotes.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/listquotes) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a quote | `GET /api/external/v2/quotes/{id}` | [`GetQuoteWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getQuote.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getquote) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List invoice line sections for a quote | `GET /api/external/v2/quotes/{quote_id}/invoice_line_sections` | [`GetQuoteInvoiceLineSectionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getQuoteInvoiceLineSections.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getquoteinvoicelinesections) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List invoice lines for a quote | `GET /api/external/v2/quotes/{quote_id}/invoice_lines` | [`GetQuoteInvoiceLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getQuoteInvoiceLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getquoteinvoicelines) | Documentation corrigée par [#9](https://github.com/ritoon/sdk-pennylane/pull/9) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List appendices of a quote | `GET /api/external/v2/quotes/{quote_id}/appendices` | [`GetQuoteAppendicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getQuoteAppendices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getquoteappendices) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a quote | `POST /api/external/v2/quotes` | [`PostQuotesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postQuotes.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postquotes) | [union Go](#ecart-postquotes)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Upload an appendix for a quote | `POST /api/external/v2/quotes/{quote_id}/appendices` | [`PostQuoteAppendicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postQuoteAppendices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postquoteappendices) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Send a quote by email | `POST /api/external/v2/quotes/{id}/send_by_email` | [`SendByEmailQuoteWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/sendByEmailQuote.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/sendbyemailquote) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a quote | `PUT /api/external/v2/quotes/{id}` | [`UpdateQuoteWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/updateQuote.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updatequote) | [union Go](#ecart-updatequote)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update status of a quote | `PUT /api/external/v2/quotes/{id}/update_status` | [`UpdateStatusQuoteWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/updateStatusQuote.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updatestatusquote) | Aucun écart dans le périmètre vérifié |

### Supplier invoices


**Supplier Invoices**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List invoice lines for a supplier invoice | `GET /api/external/v2/supplier_invoices/{supplier_invoice_id}/invoice_lines` | [`GetSupplierInvoiceLinesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getSupplierInvoiceLines.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierinvoicelines) | [schéma](#ecart-getsupplierinvoicelines)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List supplier invoices | `GET /api/external/v2/supplier_invoices` | [`GetSupplierInvoicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getSupplierInvoices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierinvoices) | Documentation corrigée par [#9](https://github.com/ritoon/sdk-pennylane/pull/9) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a supplier invoice | `GET /api/external/v2/supplier_invoices/{id}` | [`GetSupplierInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getSupplierInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierinvoice) | Documentation corrigée par [#9](https://github.com/ritoon/sdk-pennylane/pull/9) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List categories of a supplier invoice | `GET /api/external/v2/supplier_invoices/{supplier_invoice_id}/categories` | [`GetSupplierInvoiceCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getSupplierInvoiceCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierinvoicecategories) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List payments for a supplier invoice | `GET /api/external/v2/supplier_invoices/{supplier_invoice_id}/payments` | [`GetSupplierInvoicePaymentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getSupplierInvoicePayments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierinvoicepayments) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List matched transactions for a supplier invoice | `GET /api/external/v2/supplier_invoices/{supplier_invoice_id}/matched_transactions` | [`GetSupplierInvoiceMatchedTransactionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getSupplierInvoiceMatchedTransactions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplierinvoicematchedtransactions) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Import a supplier invoice with a file attached | `POST /api/external/v2/supplier_invoices/import` | [`ImportSupplierInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/importSupplierInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/importsupplierinvoice) | Documentation corrigée par [#9](https://github.com/ritoon/sdk-pennylane/pull/9) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Link a purchase request to a supplier invoice | `POST /api/external/v2/supplier_invoices/{supplier_invoice_id}/linked_purchase_requests` | [`PostSupplierInvoiceLinkedPurchaseRequestsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postSupplierInvoiceLinkedPurchaseRequests.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postsupplierinvoicelinkedpurchaserequests) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Import a supplier e-invoice | `POST /api/external/v2/supplier_invoices/e_invoices/imports` | [`CreateSupplierInvoiceEInvoiceImportWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/createSupplierInvoiceEInvoiceImport.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/createsupplierinvoiceeinvoiceimport) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a supplier invoice | `PUT /api/external/v2/supplier_invoices/{id}` | [`PutSupplierInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putSupplierInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putsupplierinvoice) | [union Go](#ecart-putsupplierinvoice)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Categorize a supplier invoice | `PUT /api/external/v2/supplier_invoices/{supplier_invoice_id}/categories` | [`PutSupplierInvoiceCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putSupplierInvoiceCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putsupplierinvoicecategories) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a supplier invoice payment status | `PUT /api/external/v2/supplier_invoices/{supplier_invoice_id}/payment_status` | [`UpdateSupplierInvoicePaymentStatusWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/updateSupplierInvoicePaymentStatus.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updatesupplierinvoicepaymentstatus) | Documentation corrigée par [#9](https://github.com/ritoon/sdk-pennylane/pull/9) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Validate the accounting of a supplier invoice | `PUT /api/external/v2/supplier_invoices/{id}/validate_accounting` | [`ValidateAccountingSupplierInvoiceWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/ValidateAccountingSupplierInvoice.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/validateaccountingsupplierinvoice) | Documentation corrigée par [#9](https://github.com/ritoon/sdk-pennylane/pull/9) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update e-invoice status for a supplier invoice | `PUT /api/external/v2/supplier_invoices/{supplier_invoice_id}/e_invoice_status` | [`PutSupplierInvoiceEInvoiceStatusWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putSupplierInvoiceEInvoiceStatus.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putsupplierinvoiceeinvoicestatus) | [union Go](#ecart-putsupplierinvoiceeinvoicestatus)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |

**Purchase Requests**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List purchase requests | `GET /api/external/v2/purchase_requests` | [`GetPurchaseRequestsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getPurchaseRequests.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getpurchaserequests) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a purchase request | `GET /api/external/v2/purchase_requests/{id}` | [`GetPurchaseRequestWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getPurchaseRequest.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getpurchaserequest) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Import a purchase order. | `POST /api/external/v2/purchase_requests/imports` | [`CreatePurchaseRequestImportWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/createPurchaseRequestImport.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/createpurchaserequestimport) | Aucun écart dans le périmètre vérifié |

**Suppliers**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List suppliers | `GET /api/external/v2/suppliers` | [`GetSuppliersWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getSuppliers.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsuppliers) | [schéma](#ecart-getsuppliers)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a supplier | `GET /api/external/v2/suppliers/{id}` | [`GetSupplierWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getSupplier.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsupplier) | [schéma](#ecart-getsupplier)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a Supplier | `POST /api/external/v2/suppliers` | [`PostSupplierWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postSupplier.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postsupplier) | [schéma](#ecart-postsupplier)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a supplier | `PUT /api/external/v2/suppliers/{id}` | [`PutSupplierWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putSupplier.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putsupplier) | [schéma](#ecart-putsupplier)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List categories of a supplier | `GET /api/external/v2/suppliers/{supplier_id}/categories` | [`GetSupplierCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getSupplierCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getsuppliercategories) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Categorize a supplier | `PUT /api/external/v2/suppliers/{supplier_id}/categories` | [`PutSupplierCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putSupplierCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putsuppliercategories) | Aucun écart dans le périmètre vérifié |

### Transactions


**Bank accounts**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List bank establishments | `GET /api/external/v2/bank_establishments` | [`GetBankEstablishmentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getBankEstablishments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbankestablishments) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List bank accounts | `GET /api/external/v2/bank_accounts` | [`GetBankAccountsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getBankAccounts.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbankaccounts) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a bank account | `GET /api/external/v2/bank_accounts/{id}` | [`GetBankAccountWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getBankAccount.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbankaccount) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a bank account | `POST /api/external/v2/bank_accounts` | [`PostBankAccountWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postBankAccount.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postbankaccount) | Aucun écart dans le périmètre vérifié |

**Transactions**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List transactions | `GET /api/external/v2/transactions` | [`GetTransactionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getTransactions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/gettransactions) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Retrieve a transaction | `GET /api/external/v2/transactions/{id}` | [`GetTransactionWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getTransaction.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/gettransaction) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List invoices matched to a bank transaction | `GET /api/external/v2/transactions/{transaction_id}/matched_invoices` | [`GetTransactionMatchedInvoicesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getTransactionMatchedInvoices.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/gettransactionmatchedinvoices) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List categories of a bank transaction | `GET /api/external/v2/transactions/{transaction_id}/categories` | [`GetTransactionCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getTransactionCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/gettransactioncategories) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a transaction | `POST /api/external/v2/transactions` | [`CreateTransactionWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/createTransaction.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/createtransaction) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Match a transaction to a customer invoice | `POST /api/external/v2/customer_invoices/{customer_invoice_id}/matched_transactions` | [`PostCustomerInvoiceMatchedTransactionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postCustomerInvoiceMatchedTransactions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcustomerinvoicematchedtransactions) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Match a transaction to a supplier invoice | `POST /api/external/v2/supplier_invoices/{supplier_invoice_id}/matched_transactions` | [`PostSupplierInvoiceMatchedTransactionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postSupplierInvoiceMatchedTransactions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postsupplierinvoicematchedtransactions) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Categorize a bank transaction | `PUT /api/external/v2/transactions/{transaction_id}/categories` | [`PutTransactionCategoriesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putTransactionCategories.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/puttransactioncategories) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a transaction | `PUT /api/external/v2/transactions/{id}` | [`UpdateTransactionWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/updateTransaction.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/updatetransaction) | [union Go](#ecart-updatetransaction)  · corrigé et vérifié après fusion de [#10](https://github.com/ritoon/sdk-pennylane/pull/10) |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Unmatch a transaction to a customer invoice | `DELETE /api/external/v2/customer_invoices/{customer_invoice_id}/matched_transactions/{id}` | [`DeleteCustomerInvoiceMatchedTransactionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/deleteCustomerInvoiceMatchedTransactions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/deletecustomerinvoicematchedtransactions) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Unmatch a transaction to a supplier invoice | `DELETE /api/external/v2/supplier_invoices/{supplier_invoice_id}/matched_transactions/{id}` | [`DeleteSupplierInvoiceMatchedTransactionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/deleteSupplierInvoiceMatchedTransactions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/deletesupplierinvoicematchedtransactions) | Aucun écart dans le périmètre vérifié |

### Users


**Users**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | User Profile | `GET /api/external/v2/me` | [`GetMeWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getMe.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getme) | Aucun écart dans le périmètre vérifié |

### PA Registrations


**PA Registrations**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List PA Registrations | `GET /api/external/v2/pa_registrations` | [`GetPaRegistrationsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getPaRegistrations.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getparegistrations) | Aucun écart dans le périmètre vérifié |

### Webhooks


**Webhook Subscriptions**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Get a webhook subscription | `GET /api/external/v2/webhook_subscriptions/{id}` | [`GetWebhookSubscriptionWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getWebhookSubscription.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getwebhooksubscription) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Update a webhook subscription | `PUT /api/external/v2/webhook_subscriptions/{id}` | [`PutWebhookSubscriptionWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/putWebhookSubscription.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/putwebhooksubscription) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Delete a webhook subscription | `DELETE /api/external/v2/webhook_subscriptions/{id}` | [`DeleteWebhookSubscriptionWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/deleteWebhookSubscription.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/deletewebhooksubscription) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List webhook subscriptions | `GET /api/external/v2/webhook_subscriptions` | [`GetWebhookSubscriptionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getWebhookSubscriptions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getwebhooksubscriptions) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Create a webhook subscription | `POST /api/external/v2/webhook_subscriptions` | [`PostWebhookSubscriptionsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postWebhookSubscriptions.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postwebhooksubscriptions) | Aucun écart dans le périmètre vérifié |

**Webhook Events**

- [supplier_invoice.e_invoicing_received](https://pennylane.readme.io/reference/supplier_invoicee_invoicing_received) — événement reçu, hors décompte des endpoints HTTP ; prise en charge du récepteur non évaluée ici.
- [customer_invoice.e_invoicing_status_updated](https://pennylane.readme.io/reference/customer_invoicee_invoicing_status_updated) — événement reçu, hors décompte des endpoints HTTP ; prise en charge du récepteur non évaluée ici.
- [dms_file.created](https://pennylane.readme.io/reference/dms_filecreated) — événement reçu, hors décompte des endpoints HTTP ; prise en charge du récepteur non évaluée ici.

### Company V2


**Customer Invoices**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List installments for a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/installments` | [`GetCustomerInvoiceInstallmentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerInvoiceInstallments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoiceinstallments) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Mark a customer invoice installment as paid | `PUT /api/external/v2/customer_invoices/{customer_invoice_id}/installments/{id}/mark_as_paid` | [`MarkAsPaidCustomerInvoiceInstallmentWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/markAsPaidCustomerInvoiceInstallment.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/markaspaidcustomerinvoiceinstallment) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List comments of a customer invoice | `GET /api/external/v2/customer_invoices/{customer_invoice_id}/comments` | [`GetCustomerInvoiceCommentsWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getCustomerInvoiceComments.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getcustomerinvoicecomments) | Aucun écart dans le périmètre vérifié |
| ✅ présent | ✅ vérifiée | ⚪ non testée | Add a comment to a customer invoice | `POST /api/external/v2/customer_invoices/{customer_invoice_id}/comments` | [`PostCustomerInvoiceCommentWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/postCustomerInvoiceComment.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/postcustomerinvoicecomment) | Aucun écart dans le périmètre vérifié |

**Billing email templates**

| Couverture SDK | Conformité documentaire | Validation sandbox | Nom officiel de l’endpoint | Méthode et chemin HTTP | Implémentation / preuve | Documentation officielle | Constat |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ présent | ✅ vérifiée | ⚪ non testée | List billing email templates | `GET /api/external/v2/billing_email_templates` | [`GetBillingEmailTemplatesWithResponse`](https://github.com/ritoon/sdk-pennylane/blob/cf0eef41b2f0c1565ef86d21457c76c52e67f5fb/docs/endpoints/getBillingEmailTemplates.md) · Test OK | [Pennylane](https://pennylane.readme.io/reference/getbillingemailtemplates) | Aucun écart dans le périmètre vérifié |


Preuves du suivi : [comparaison après #9](https://raw.githubusercontent.com/wiki/ritoon/sdk-pennylane/audits/2026-11-24/after-pr9-comparison.json), [comparaison de la branche #10 à `a31632598b14`](https://raw.githubusercontent.com/wiki/ritoon/sdk-pennylane/audits/2026-11-24/pr10-comparison.json), [233 contrôles JSON de #10](https://raw.githubusercontent.com/wiki/ritoon/sdk-pennylane/audits/2026-11-24/pr10-roundtrip.json).

## Méthode et preuves de l’audit initial du 24 novembre 2026

- Téléchargement complet de l’index et des 189 fiches officielles, avec [empreintes SHA-256](https://raw.githubusercontent.com/wiki/ritoon/sdk-pennylane/audits/2026-11-24/downloads.json) ; chaque endpoint contient son OpenAPI.
- Résolution des références, comparaison des méthodes, chemins, serveurs, paramètres, encodages, champs, types, unions, nullabilité, propriétés obligatoires, contraintes, pagination, réponses et scopes. Les `allOf` primitifs sont normalisés comme dans le générateur du SDK ; aucun conflit de contraintes n’a été détecté lors de cette normalisation. Les différences de description et d’exemple sont conservées séparément, sans être confondues avec les différences de schéma.
- Régénération avec la configuration et la version du générateur du dépôt : le client du contrat embarqué est identique au fichier versionné. Une génération isolée avec les schémas actuels confirme les ajouts de champs. Aucune modification fonctionnelle du SDK n’a été conservée.
- Inspection des unions de requête : 17 opérations exposent des types dont le champ interne `union` n’est pas accompagné de `MarshalJSON`/`UnmarshalJSON`.
- **227 contrôles JSON** sur des payloads synthétiques construits depuis les schémas officiels, via un transport HTTP simulé : **25 signalent une perte de champ ou une erreur d’encodage/décodage**. Ces contrôles explorent une variante représentative des unions, pas toutes les combinaisons ni les règles métier. Les cas sans JSON et le multipart sont couverts par les tests HTTP/multipart existants.
- Relance de `go test -count=1 -json ./...` : quatre paquets réussis et 186 sous-tests de contrat HTTP réussis. Ces tests ne contredisent pas les écarts reproduits : ils n’exercent pas les mêmes valeurs.

Preuves téléchargeables : [synthèse](https://raw.githubusercontent.com/wiki/ritoon/sdk-pennylane/audits/2026-11-24/summary.json), [différences détaillées](https://raw.githubusercontent.com/wiki/ritoon/sdk-pennylane/audits/2026-11-24/comparison.json), [résultats JSON](https://raw.githubusercontent.com/wiki/ritoon/sdk-pennylane/audits/2026-11-24/roundtrip.json), [audit des unions](https://raw.githubusercontent.com/wiki/ritoon/sdk-pennylane/audits/2026-11-24/union-audit.json).

La validation ✅ est **documentaire et locale**, sur le commit et les fiches capturées. Elle ne certifie pas l’acceptation par Pennylane de toutes les combinaisons de données, les autorisations effectives du token ou le fonctionnement des services externes. La colonne sandbox reste donc non testée. Le SDK est un client de transport : les contraintes métier restent validées par le serveur ; l’absence de validation locale générale n’est pas comptée comme un défaut.

### Reproduire

Les scripts sont conservés dans le dépôt Git du wiki, sous `audits/2026-11-24/`. Avec un checkout du SDK au commit audité et Go, Python et curl installés :

```bash
export SDK_REPO=/chemin/vers/sdk-pennylane
cd /chemin/vers/sdk-pennylane.wiki/audits/2026-11-24
python3 download.py
python3 compare.py
python3 fixtures.py
cd harness
go mod edit -replace "github.com/ritoon/sdk-pennylane=$SDK_REPO"
go run -mod=mod . > ../roundtrip.json
```

Une nouvelle exécution télécharge la documentation du jour ; elle peut donc produire d’autres résultats. Les empreintes de cette campagne permettent d’identifier l’instantané audité.

## Historique des écarts identifiés

Les détails ci-dessous conservent les constats **historiques, désormais résolus** : les sept cas purement documentaires ont été corrigés par #9 ; les différences de schéma et les unions ont été corrigées par #10, fusionnée sur `main`. Les 28 opérations concernées ont été recontrôlées après fusion. Les erreurs et pertes de champs décrites ci-dessous ne décrivent plus le commit courant. L’exemple de création de client utilise désormais le corps typé et ses méthodes d’union.

### Ecart-ValidateAccountingSupplierInvoice

`PUT /api/external/v2/supplier_invoices/{id}/validate_accounting` · [Documentation officielle](https://pennylane.readme.io/reference/validateaccountingsupplierinvoice)

- Documentation locale : La définition de `remaining_amount_without_tax` doit préciser l’exclusion de la retenue espagnole IRPF, le cas échéant.

### Ecart-getBillingSubscription

`GET /api/external/v2/billing_subscriptions/{id}` · [Documentation officielle](https://pennylane.readme.io/reference/getbillingsubscription)

- Différence de contrainte : `/responses/200/content/application~1json/schema/properties/customer_invoice_data/properties/exchange_rate/pattern` ; SDK `<ABSENT>` ; officiel `"^-?\\d+(\\.\\d+)?$"`.
- Documentation locale : La condition d’adresse e-mail ou de mandat SEPA Core existant pour `pro_account_sepa_core` doit être ajoutée à la description locale.

### Ecart-getBillingSubscriptions

`GET /api/external/v2/billing_subscriptions` · [Documentation officielle](https://pennylane.readme.io/reference/getbillingsubscriptions)

- Différence de contrainte : `/responses/200/content/application~1json/schema/properties/items/items/properties/customer_invoice_data/properties/exchange_rate/pattern` ; SDK `<ABSENT>` ; officiel `"^-?\\d+(\\.\\d+)?$"`.
- Documentation locale : La condition d’adresse e-mail ou de mandat SEPA Core existant pour `pro_account_sepa_core` doit être ajoutée à la description locale.

### Ecart-getCommercialDocumentInvoiceLines

`GET /api/external/v2/commercial_documents/{commercial_document_id}/invoice_lines` · [Documentation officielle](https://pennylane.readme.io/reference/getcommercialdocumentinvoicelines)

- Champ absent du contrat et des types locaux : `/responses/200/content/application~1json/schema/properties/items/items/properties/custom_fields`.
- Champs désormais requis dans le schéma : `custom_fields`.
- Exemples ou métadonnées documentaires à actualiser ; voir le diff détaillé.
- Reproduction locale : response → /items/0/custom_fields: field lost.

### Ecart-getCustomerInvoiceInvoiceLines

`GET /api/external/v2/customer_invoices/{customer_invoice_id}/invoice_lines` · [Documentation officielle](https://pennylane.readme.io/reference/getcustomerinvoiceinvoicelines)

- Champ absent du contrat et des types locaux : `/responses/200/content/application~1json/schema/properties/items/items/properties/ean_code`.
- Champ absent du contrat et des types locaux : `/responses/200/content/application~1json/schema/properties/items/items/properties/ledger_account`.
- Champs désormais requis dans le schéma : `ean_code`, `ledger_account`.
- Documentation locale : Les descriptions des champs personnalisés doivent être actualisées : `api_name`, formats de valeur et/ou caractère expérimental selon les champs concernés.
- Reproduction locale : response → /items/0/ean_code: field lost.

### Ecart-getCustomerInvoices

`GET /api/external/v2/customer_invoices` · [Documentation officielle](https://pennylane.readme.io/reference/getcustomerinvoices)

- Champ absent du contrat et des types locaux : `/responses/200/content/application~1json/schema/allOf/1/properties/included/properties/invoice_lines/additionalProperties/properties/items/items/properties/ean_code`.
- Champ absent du contrat et des types locaux : `/responses/200/content/application~1json/schema/allOf/1/properties/included/properties/invoice_lines/additionalProperties/properties/items/items/properties/ledger_account`.
- Champs désormais requis dans le schéma : `ean_code`, `ledger_account`.
- Documentation locale : Les descriptions des champs personnalisés doivent être actualisées : `api_name`, formats de valeur et/ou caractère expérimental selon les champs concernés.
- Reproduction locale : response → /included/invoice_lines/audit/items/0/ean_code: field lost.

### Ecart-getQuoteInvoiceLines

`GET /api/external/v2/quotes/{quote_id}/invoice_lines` · [Documentation officielle](https://pennylane.readme.io/reference/getquoteinvoicelines)

- Documentation locale : Les descriptions des champs personnalisés doivent être actualisées : `api_name`, formats de valeur et/ou caractère expérimental selon les champs concernés.

### Ecart-getSupplier

`GET /api/external/v2/suppliers/{id}` · [Documentation officielle](https://pennylane.readme.io/reference/getsupplier)

- Champ absent du contrat et des types locaux : `/responses/200/content/application~1json/schema/properties/bic`.
- Champs désormais requis dans le schéma : `bic`.
- Exemples ou métadonnées documentaires à actualiser ; voir le diff détaillé.
- Reproduction locale : response → /bic: field lost.

### Ecart-getSupplierInvoice

`GET /api/external/v2/supplier_invoices/{id}` · [Documentation officielle](https://pennylane.readme.io/reference/getsupplierinvoice)

- Documentation locale : La définition de `remaining_amount_without_tax` doit préciser l’exclusion de la retenue espagnole IRPF, le cas échéant.

### Ecart-getSupplierInvoiceLines

`GET /api/external/v2/supplier_invoices/{supplier_invoice_id}/invoice_lines` · [Documentation officielle](https://pennylane.readme.io/reference/getsupplierinvoicelines)

- Champ absent du contrat et des types locaux : `/responses/200/content/application~1json/schema/properties/items/items/properties/ledger_account`.
- Champs désormais requis dans le schéma : `ledger_account`.
- Exemples ou métadonnées documentaires à actualiser ; voir le diff détaillé.
- Reproduction locale : response → /items/0/ledger_account: field lost.

### Ecart-getSupplierInvoices

`GET /api/external/v2/supplier_invoices` · [Documentation officielle](https://pennylane.readme.io/reference/getsupplierinvoices)

- Documentation locale : La définition de `remaining_amount_without_tax` doit préciser l’exclusion de la retenue espagnole IRPF, le cas échéant.

### Ecart-getSuppliers

`GET /api/external/v2/suppliers` · [Documentation officielle](https://pennylane.readme.io/reference/getsuppliers)

- Champ absent du contrat et des types locaux : `/responses/200/content/application~1json/schema/properties/items/items/properties/bic`.
- Champs désormais requis dans le schéma : `bic`.
- Exemples ou métadonnées documentaires à actualiser ; voir le diff détaillé.
- Reproduction locale : response → /items/0/bic: field lost.

### Ecart-importCustomerInvoices

`POST /api/external/v2/customer_invoices/import` · [Documentation officielle](https://pennylane.readme.io/reference/importcustomerinvoices)

- Union(s) de requête sans encodeur/décodeur JSON : `/InvoiceLines/PerformancePeriod`; `/SaleType`. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Documentation locale : Les conditions de transmission PA des imports et les réponses 422 liées à la conversion doivent être actualisées.
- Reproduction locale : request-unmarshal → json: cannot unmarshal string into Go struct field ImportCustomerInvoicesJSONRequestBody.sale_type of type pennylane.ImportCustomerInvoicesJSONBody_SaleType.

### Ecart-importSupplierInvoice

`POST /api/external/v2/supplier_invoices/import` · [Documentation officielle](https://pennylane.readme.io/reference/importsupplierinvoice)

- Documentation locale : La définition de `remaining_amount_without_tax` doit préciser l’exclusion de la retenue espagnole IRPF, le cas échéant.

### Ecart-postBillingSubscriptions

`POST /api/external/v2/billing_subscriptions` · [Documentation officielle](https://pennylane.readme.io/reference/postbillingsubscriptions)

- Différence de contrainte : `/responses/201/content/application~1json/schema/properties/customer_invoice_data/properties/exchange_rate/pattern` ; SDK `<ABSENT>` ; officiel `"^-?\\d+(\\.\\d+)?$"`.
- Union(s) de requête sans encodeur/décodeur JSON : `/Mode`. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Documentation locale : La condition d’adresse e-mail ou de mandat SEPA Core existant pour `pro_account_sepa_core` doit être ajoutée à la description locale.
- Reproduction locale : request → /mode/email_settings: field lost.

### Ecart-postCategories

`POST /api/external/v2/categories` · [Documentation officielle](https://pennylane.readme.io/reference/postcategories)

- Union(s) de requête sans encodeur/décodeur JSON : `/Direction`. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Reproduction locale : request-unmarshal → json: cannot unmarshal string into Go struct field PostCategoriesJSONRequestBody.direction of type pennylane.PostCategoriesJSONBody_Direction.

### Ecart-postCommercialDocuments

`POST /api/external/v2/commercial_documents` · [Documentation officielle](https://pennylane.readme.io/reference/postcommercialdocuments)

- Champ absent du contrat et des types locaux : `/requestBody/content/application~1json/schema/properties/invoice_lines/items/oneOf/0/properties/custom_fields`.
- Champ absent du contrat et des types locaux : `/requestBody/content/application~1json/schema/properties/invoice_lines/items/oneOf/1/properties/custom_fields`.
- Union(s) de requête sans encodeur/décodeur JSON : `/InvoiceLines`. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Exemples ou métadonnées documentaires à actualiser ; voir le diff détaillé.
- Reproduction locale : request → /invoice_lines/0/section_rank: field lost.

### Ecart-postCustomer

`POST /api/external/v2/customers` · [Documentation officielle](https://pennylane.readme.io/reference/postcustomer)

- Union(s) de requête sans encodeur/décodeur JSON : **corps entier**. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Reproduction locale : request → /delivery_address: field lost.

### Ecart-postCustomerInvoices

`POST /api/external/v2/customer_invoices` · [Documentation officielle](https://pennylane.readme.io/reference/postcustomerinvoices)

- Union(s) de requête sans encodeur/décodeur JSON : **corps entier**. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Documentation locale : Les descriptions des champs personnalisés doivent être actualisées : `api_name`, formats de valeur et/ou caractère expérimental selon les champs concernés.
- Reproduction locale : request → /deadline: field lost.

### Ecart-postFileAttachments

`POST /api/external/v2/file_attachments` · [Documentation officielle](https://pennylane.readme.io/reference/postfileattachments)

- Différence de contrainte : `/requestBody/content/multipart~1form-data/schema/properties/filename/pattern` ; SDK `<ABSENT>` ; officiel `"^[^\\x00]*$"`.
- Exemples ou métadonnées documentaires à actualiser ; voir le diff détaillé.

### Ecart-postProducts

`POST /api/external/v2/products` · [Documentation officielle](https://pennylane.readme.io/reference/postproducts-1)

- Champ absent du contrat et des types locaux : `/requestBody/content/application~1json/schema/properties/ean_code`.
- Union(s) de requête sans encodeur/décodeur JSON : `/CustomFields/Value`. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Exemples ou métadonnées documentaires à actualiser ; voir le diff détaillé.
- Reproduction locale : request-unmarshal → json: cannot unmarshal string into Go struct field PostProductsJSONRequestBody.custom_fields.0.value of type pennylane.PostProductsJSONBody_CustomFields_Value.

### Ecart-postQuotes

`POST /api/external/v2/quotes` · [Documentation officielle](https://pennylane.readme.io/reference/postquotes)

- Union(s) de requête sans encodeur/décodeur JSON : `/InvoiceLines`. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Documentation locale : Les descriptions des champs personnalisés doivent être actualisées : `api_name`, formats de valeur et/ou caractère expérimental selon les champs concernés.
- Reproduction locale : request → /invoice_lines/0/quantity: field lost.

### Ecart-postSupplier

`POST /api/external/v2/suppliers` · [Documentation officielle](https://pennylane.readme.io/reference/postsupplier)

- Champ absent du contrat et des types locaux : `/responses/201/content/application~1json/schema/properties/bic`.
- Champs désormais requis dans le schéma : `bic`.
- Exemples ou métadonnées documentaires à actualiser ; voir le diff détaillé.
- Reproduction locale : response → /bic: field lost.

### Ecart-putBillingSubscriptions

`PUT /api/external/v2/billing_subscriptions/{id}` · [Documentation officielle](https://pennylane.readme.io/reference/putbillingsubscriptions)

- Différence de contrainte : `/responses/200/content/application~1json/schema/properties/customer_invoice_data/properties/exchange_rate/pattern` ; SDK `<ABSENT>` ; officiel `"^-?\\d+(\\.\\d+)?$"`.
- Union(s) de requête sans encodeur/décodeur JSON : `/Mode`. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Documentation locale : La condition d’adresse e-mail ou de mandat SEPA Core existant pour `pro_account_sepa_core` doit être ajoutée à la description locale.
- Reproduction locale : request → /mode/type: field lost.

### Ecart-putProduct

`PUT /api/external/v2/products/{id}` · [Documentation officielle](https://pennylane.readme.io/reference/putproduct)

- Champ absent du contrat et des types locaux : `/requestBody/content/application~1json/schema/properties/ean_code`.
- Union(s) de requête sans encodeur/décodeur JSON : `/CustomFields/Value`. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Exemples ou métadonnées documentaires à actualiser ; voir le diff détaillé.
- Reproduction locale : request-unmarshal → json: cannot unmarshal string into Go struct field PutProductJSONRequestBody.custom_fields.0.value of type pennylane.PutProductJSONBody_CustomFields_Value.

### Ecart-putSupplier

`PUT /api/external/v2/suppliers/{id}` · [Documentation officielle](https://pennylane.readme.io/reference/putsupplier)

- Champ absent du contrat et des types locaux : `/responses/200/content/application~1json/schema/properties/bic`.
- Champs désormais requis dans le schéma : `bic`.
- Exemples ou métadonnées documentaires à actualiser ; voir le diff détaillé.
- Reproduction locale : response → /bic: field lost.

### Ecart-putSupplierInvoice

`PUT /api/external/v2/supplier_invoices/{id}` · [Documentation officielle](https://pennylane.readme.io/reference/putsupplierinvoice)

- Union(s) de requête sans encodeur/décodeur JSON : `/InvoiceLines/Update/LedgerEntryLine/Label`. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Documentation locale : La définition de `remaining_amount_without_tax` doit préciser l’exclusion de la retenue espagnole IRPF, le cas échéant.
- Reproduction locale : request-unmarshal → json: cannot unmarshal string into Go struct field PutSupplierInvoiceJSONRequestBody.invoice_lines.update.0.ledger_entry_line.label of type pennylane.PutSupplierInvoiceJSONBody_InvoiceLines_Update_LedgerEntryLine_Label.

### Ecart-putSupplierInvoiceEInvoiceStatus

`PUT /api/external/v2/supplier_invoices/{supplier_invoice_id}/e_invoice_status` · [Documentation officielle](https://pennylane.readme.io/reference/putsupplierinvoiceeinvoicestatus)

- Union(s) de requête sans encodeur/décodeur JSON : **corps entier**. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Documentation locale : La définition de `remaining_amount_without_tax` doit préciser l’exclusion de la retenue espagnole IRPF, le cas échéant.
- Reproduction locale : request → /status: field lost.

### Ecart-sendToPaCustomerInvoice

`POST /api/external/v2/customer_invoices/{id}/send_to_pa` · [Documentation officielle](https://pennylane.readme.io/reference/sendtopacustomerinvoice)

- Documentation locale : Les conditions de transmission PA des imports et les réponses 422 liées à la conversion doivent être actualisées.

### Ecart-updateCommercialDocument

`PUT /api/external/v2/commercial_documents/{id}` · [Documentation officielle](https://pennylane.readme.io/reference/updatecommercialdocument)

- Champ absent du contrat et des types locaux : `/requestBody/content/application~1json/schema/properties/invoice_lines/properties/create/items/oneOf/0/properties/custom_fields`.
- Champ absent du contrat et des types locaux : `/requestBody/content/application~1json/schema/properties/invoice_lines/properties/create/items/oneOf/1/properties/custom_fields`.
- Champ absent du contrat et des types locaux : `/requestBody/content/application~1json/schema/properties/invoice_lines/properties/update/items/properties/custom_fields`.
- Union(s) de requête sans encodeur/décodeur JSON : `/InvoiceLines/Create`. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Exemples ou métadonnées documentaires à actualiser ; voir le diff détaillé.
- Reproduction locale : request → /invoice_lines/create/0/section_rank: field lost.

### Ecart-updateCustomerInvoice

`PUT /api/external/v2/customer_invoices/{id}` · [Documentation officielle](https://pennylane.readme.io/reference/updatecustomerinvoice)

- Union(s) de requête sans encodeur/décodeur JSON : **corps entier**. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Documentation locale : Les descriptions des champs personnalisés doivent être actualisées : `api_name`, formats de valeur et/ou caractère expérimental selon les champs concernés.
- Reproduction locale : request → /currency: field lost.

### Ecart-updateImportedCustomerInvoice

`PUT /api/external/v2/customer_invoices/{id}/update_imported` · [Documentation officielle](https://pennylane.readme.io/reference/updateimportedcustomerinvoice)

- Union(s) de requête sans encodeur/décodeur JSON : `/InvoiceLines/Create/PerformancePeriod`; `/InvoiceLines/Update/PerformancePeriod`. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Reproduction locale : request → /invoice_lines/create/0/performance_period/start_date: field lost.

### Ecart-updateQuote

`PUT /api/external/v2/quotes/{id}` · [Documentation officielle](https://pennylane.readme.io/reference/updatequote)

- Union(s) de requête sans encodeur/décodeur JSON : `/InvoiceLines/Create`; `/InvoiceLines/Update/CustomFields/Value`. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Documentation locale : Les descriptions des champs personnalisés doivent être actualisées : `api_name`, formats de valeur et/ou caractère expérimental selon les champs concernés.
- Reproduction locale : request-unmarshal → json: cannot unmarshal string into Go struct field UpdateQuoteJSONRequestBody.invoice_lines.update.0.custom_fields.0.value of type pennylane.UpdateQuoteJSONBody_InvoiceLines_Update_CustomFields_Value.

### Ecart-updateSupplierInvoicePaymentStatus

`PUT /api/external/v2/supplier_invoices/{supplier_invoice_id}/payment_status` · [Documentation officielle](https://pennylane.readme.io/reference/updatesupplierinvoicepaymentstatus)

- Documentation locale : L’avertissement sur la suppression du rapprochement bancaire et l’annulation de transferts SEPA lors du retour à `to_be_paid` manque dans la documentation locale ; il peut affecter un paiement groupé.

### Ecart-updateTransaction

`PUT /api/external/v2/transactions/{id}` · [Documentation officielle](https://pennylane.readme.io/reference/updatetransaction)

- Union(s) de requête sans encodeur/décodeur JSON : **corps entier**. Les objets peuvent devenir `{}` et les valeurs primitives être refusées.
- Reproduction locale : request → /customer_id: field lost.

## Objectif pour valider les endpoints

### 1. Maintenir la conformité documentaire — sans sandbox

Les corrections des PR #9 et #10 sont fusionnées. Les 186 opérations sont documentées comme vérifiées ; les 28 opérations auparavant signalées ont été recontrôlées après fusion, sans écart avec leurs fiches officielles actuelles. Maintenir cette conformité lors des évolutions du portail : comparer les contrats et ajouter les tests ciblés nécessaires avant de modifier les statuts. La présence d’un endpoint et un simple HTTP 200 ne suffisent pas.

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
