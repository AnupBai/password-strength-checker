<div align="center">

# 🔐 Password Strength Checker

**Check how strong a password is, right from your Kali terminal.**

![Python](https://img.shields.io/badge/Python-3.7%2B-3776AB?logo=python&logoColor=white)
![Kali](https://img.shields.io/badge/Kali-Linux-557C94?logo=kalilinux&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-none-2ea44f)

</div>

## 🚀 Run it

Kali already includes `git` and `python3`, so there is nothing else to install.

```bash
git clone https://github.com/AnupBai/password-strength-checker.git
cd password-strength-checker
python3 checker.py
```

Type a password and press Enter. **The typing is hidden**, so you won't see characters appear.
Press Enter on an empty line to quit.

## 🖥️ Example

```text
Enter a password:
Strength: BANNED  [-----] 0/5
  * This is a common password. Choose a completely different one.

Enter a password:
Strength: STRONG  [#####] 5/5
```

## 🧠 How it scores

1. **Banned check:** passwords in `banned_passwords.txt` are rejected, including
   disguises such as `P@$$w0rd` or `Dragon2024!`.
2. **Length:** 1 point each for 8, 12 and 16 characters.
3. **Variety:** 1 point for two kinds of characters, 2 points for three or more
   (lower case, upper case, digits, symbols).
4. **Patterns:** minus 1 for sequences (`1234`), minus 1 for repeats (`aaa`).

A password shorter than 8 characters is never rated above weak.

| Score | Rating |
|---|---|
| 0-1 | WEAK |
| 2-3 | MEDIUM |
| 4-5 | STRONG |

## ✏️ Add banned words

Open `banned_passwords.txt` and add one password per line.

## ✅ Run the tests

```bash
python3 -m unittest -v
```

## 📁 Files

| File | Purpose |
|---|---|
| `checker.py` | The checker |
| `banned_passwords.txt` | Weak and banned passwords |
| `test_checker.py` | Automated tests |

## ⚠️ Note

This is a learning project. A STRONG rating does not guarantee safety: the banned list is small.
Use a different password for every account. Your input is never saved or sent anywhere.
