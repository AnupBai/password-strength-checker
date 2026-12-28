<div align="center">

# 🔐 Password Strength Checker

### Would your password survive a guess? Find out in your Kali terminal.

![Python](https://img.shields.io/badge/Python-3.7%2B-3776AB?logo=python&logoColor=white)
![Kali](https://img.shields.io/badge/Kali-Linux-557C94?logo=kalilinux&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-none-2ea44f)
![Offline](https://img.shields.io/badge/Runs-offline-8A2BE2)

[Quick start](#-quick-start) •
[Guess the rating](#-guess-the-rating) •
[How it works](#-how-it-works) •
[Customise](#%EF%B8%8F-make-it-yours)

</div>

---

## ⚡ Quick start

```bash
git clone https://github.com/AnupBai/password-strength-checker.git
cd password-strength-checker
python3 checker.py
```

> 🙈 Your typing is **hidden** on purpose, so nobody can read it over your shoulder.
> Press Enter on an empty line to quit.

## 🎮 Guess the rating

Make your guess for each one, then click to see the answer.

<details>
<summary><code>P@$$w0rd</code></summary>
<br>

⛔ **BANNED** `[-----] 0/5`. Swapping letters for symbols doesn't hide "password".
</details>

<details>
<summary><code>Dragon2024!</code></summary>
<br>

⛔ **BANNED** `[-----] 0/5`. A common word with a year and a `!` is still a common word.
</details>

<details>
<summary><code>abcd1234xyz</code></summary>
<br>

🔴 **WEAK** `[#----] 1/5`. Sequences are easy to predict.
</details>

<details>
<summary><code>Summer@2026</code></summary>
<br>

🟡 **MEDIUM** `[###--] 3/5`. It has a good mix, but it is short.
</details>

<details>
<summary><code>purple-rocket-mango</code></summary>
<br>

🟢 **STRONG** `[####-] 4/5`. Long beats complicated.
</details>

> 🚫 Don't use any password shown on this page. Once published, it's no longer secret.

## 🧠 How it works

```mermaid
flowchart TD
    A([Your password]) --> B{On the banned list?}
    B -->|Yes| C[⛔ BANNED]
    B -->|No| D[Add points for length and variety]
    D --> E[Subtract points for patterns]
    E --> F{Score}
    F -->|0-1| G[🔴 WEAK]
    F -->|2-3| H[🟡 MEDIUM]
    F -->|4-5| I[🟢 STRONG]
```

| Check | Points |
|---|---|
| 📏 At least 8, 12 and 16 characters | +1 each |
| 🎨 Two kinds of characters | +1 |
| 🌈 Three or more kinds | +1 more |
| 🔢 Sequence such as `1234` or `dcba` | -1 |
| 🔁 Repeat such as `aaa` | -1 |

The four kinds are lower case, upper case, digits and symbols.
A password shorter than 8 characters is never rated above weak.

## 🛠️ Make it yours

Add your own banned words to `banned_passwords.txt`, one per line:

```bash
echo "mycollegename" >> banned_passwords.txt
```

Then check that everything still works:

```bash
python3 -m unittest -v
```

## 📁 What's inside

```text
password-strength-checker/
├── checker.py              # the checker
├── banned_passwords.txt    # weak and banned passwords
├── test_checker.py         # automated tests
└── README.md
```

## 🗺️ Ideas to try next

- [ ] Estimate how long a password might take to crack
- [ ] Suggest a random passphrase
- [ ] Add coloured output

## ⚠️ Good to know

This is a learning project. A **STRONG** rating does not guarantee safety, because the banned list is small.
Use a different password for every account. The script never saves or sends what you type.
