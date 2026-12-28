# Budgie — 0.10.0

**Tes abonnements, repérés tout seuls dans tes relevés ; et une sécurité renforcée.**

## ⚠️ Avant de mettre à jour

- **`SECRET_KEY` est obligatoire** : Budgie ne démarre plus si elle manque, si elle fait moins de 32 caractères, ou si c'est encore la valeur d'exemple. Pour en créer une : `openssl rand -hex 32`, à mettre dans `.env`. Changer la clé déconnecte tout le monde une fois.
- **Sauvegarde ta base** : la mise à jour la transforme, et la version précédente ne sait plus la lire ensuite. Pour revenir en arrière, il faut remettre la sauvegarde.
- **Le code PIN disparaît** : le déverrouillage se fait par passkey ou en tapant la passphrase. Garde ta passphrase sous la main.
- **Règles de type « Regex »** : celles qui utilisent `(?!…)`, `(?<=…)` ou une référence arrière sont ignorées jusqu'à ce que tu les réécrives ; `\w` et `\b` ne reconnaissent plus les lettres accentuées.

## 🔁 Abonnements

- Budgie repère dans tes relevés importés les paiements qui reviennent chaque mois, chaque trimestre ou chaque année.
- La page **Abonnements** montre ce qui tourne, avec le total par mois et par an, les tarifs successifs et chaque prélèvement.
- Des étiquettes libres (Téléphone, Épargne…) filtrent la liste, chacune avec son sous-total.
- Le bouton **Gérer** ouvre une frise sur deux ans, où tu confirmes, renommes, résilies ou relies les paiements.
- Budgie signale un prélèvement après une résiliation, un abonnement qui n'est plus prélevé, et un changement de prix.

## 🔐 Sécurité

- Après la saisie de ta passphrase, Budgie propose d'activer le déverrouillage par passkey sur l'appareil.
- Les règles de catégorisation, bénéficiaires et transactions ne peuvent plus utiliser les catégories ou enveloppes d'un autre compte.
- Les règles de type « Regex » sont mieux contrôlées ; une règle inutilisable est ignorée au lieu de faire échouer toute la demande.

## 🏦 Import

- Une même ligne bancaire peut être importée dans deux comptes différents ; les doublons sont cherchés compte par compte.

---

## 🇬🇧 In English

**Your subscriptions, found by themselves in your statements; and stronger security.**

### ⚠️ Before you update

- **`SECRET_KEY` is mandatory**: Budgie no longer starts when it is missing, shorter than 32 characters, or still the example value. To create one: `openssl rand -hex 32`, then set it in `.env`. Changing the key signs everyone out once.
- **Back up your database**: the update transforms it, and the previous version can no longer read it afterwards. Going back means restoring the backup.
- **The PIN is gone**: unlock with a passkey or by typing the passphrase. Keep your passphrase at hand.
- **"Regex" rules**: those using `(?!…)`, `(?<=…)` or a backreference are ignored until you rewrite them; `\w` and `\b` no longer know accented letters.

### 🔁 Subscriptions

- Budgie finds in your imported statements the payments that come back every month, quarter or year.
- The **Subscriptions** page shows what is running, with the monthly and yearly total, successive prices and every debit.
- Free tags (Phone, Savings…) filter the list, each with its subtotal.
- The **Gérer** (manage) button opens a two-year timeline, where you confirm, rename, cancel or link payments.
- Budgie points out a debit after a cancellation, a subscription no longer debited, and a price change.

### 🔐 Security

- After you type your passphrase, Budgie offers to turn on passkey unlock on the device.
- Categorization rules, payees and transactions can no longer use another account's categories or envelopes.
- "Regex" rules are checked more strictly; a rule that cannot be used is skipped instead of failing the whole request.

### 🏦 Import

- The same bank line can be imported into two different accounts; duplicates are looked for account by account.
