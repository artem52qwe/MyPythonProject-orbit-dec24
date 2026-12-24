# Работа с системой контроля версий Git и применение стандартов кодирования PEP 8

[Исходный код и README](https://github.com/artem52qwe/MyPythonProject-orbit-dec24) · [Запрос на слияние](https://github.com/artem52qwe/MyPythonProject-orbit-dec24/pull/1) · [История](https://github.com/artem52qwe/MyPythonProject-orbit-dec24/commits/master/)

## Назначение проекта

Планетарий. Программа регистрирует код заказа и считает итог в целых рублях. Пять билетов по 300 рублей стоят 1500 рублей. Начиная с десяти билетов действует групповая цена 240 за каждый. Имя MyPythonProject дополнено обозначением проекта, чтобы разделить варианты.

## Подготовка среды

git version 2.56.0.windows.4, Python 3.12.16. Рабочая ветка по умолчанию — master. В корне находятся main.py для запуска, orders.py для хранения записей в памяти, tariff.py для вычислений, example.py с приветствием, test_orders.py и README.md.

Для повторения сборки в PowerShell из папки проекта выполните команды ниже. При проверке использован интерпретатор отдельного окружения my_project с подключёнными инструментами проверки. Пакеты нужны только для разработки. Версии для воспроизводимой сборки можно зафиксировать через pip freeze. В app.zip вошли исходники, описание и список зависимостей. Архив распакован в чистую папку, main.py запущен повторно.

```powershell
python -m venv my_project
.\my_project\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest -v
python -m flake8 main.py example.py orders.py tariff.py test_orders.py
python -m zipfile -c app.zip main.py example.py orders.py tariff.py test_orders.py requirements.txt README.md
```


## Ветки и реализация

После Initial commit файл example.py получил функцию greet. Исправленная версия вошла в Applied PEP 8. Команда git switch -c codex/orders создала ветку и переключила рабочий каталог. В ней добавлен класс Orders. Пустой и повторный номер отклоняются до изменения словаря.

## Слияние и проверка

Ветку orders объединил с master через --no-ff. Затем в codex/tariff добавлены расчёт и тесты. При самопроверке PR №1 добавлен случай с десятью единицами. Изменения объединены на GitHub, локальная ветка обновлена через pull --ff-only. Конфликтов не возникло. Независимое ревью однокурсником не проводилось. В отдельной ветке new_branch добавлен пример ввода, затем пример перенесён в README и отдельный файл удалён через git rm.

## Проверка PEP 8

До исправления
```python
def greet( ):
  print( "Добро пожаловать! Планетарий" )


if __name__=="__main__":
  greet()
```

```text
example.py:1:11: E201 whitespace after '('
example.py:2:3: E111 indentation is not a multiple of 4
example.py:2:9: E201 whitespace after '('
example.py:2:40: E202 whitespace before ')'
example.py:5:12: E225 missing whitespace around operator
example.py:6:3: E111 indentation is not a multiple of 4
```

После autopep8 убраны пробелы у внутренних границ скобок, отступы приведены к четырём пробелам, вокруг сравнения добавлены пробелы. Повторный запуск flake8 для пяти исходных файлов завершился с кодом 0 без сообщений.
```python
def greet():
    print("Добро пожаловать! Планетарий")


if __name__ == "__main__":
    greet()
```

## orders.py

```python
class Orders:
    """Register one positive quantity per order code."""

    def __init__(self):
        self.items = {}

    def add_order(self, key, count):
        if not key.strip() or key.strip() in self.items:
            raise ValueError("Invalid or duplicate code")
        if type(count) is not int or count < 1:
            raise ValueError("Invalid count")
        self.items[key.strip()] = count
```

## tariff.py

```python
def price(units):
    """Return the total in whole rubles."""
    if type(units) is not int or units <= 0:
        raise ValueError("Positive integer required")
    return units * (300 if units < 10 else 240)
```

## main.py

```python
from example import greet
from orders import Orders
from tariff import price


if __name__ == "__main__":
    greet()
    book = Orders()
    book.add_order("A1", 5)
    print(price(book.items["A1"]), "RUB")
```

## Запуск и тесты

```text
test_invalid (test_orders.Checks.test_invalid) ... ok
test_order (test_orders.Checks.test_order) ... ok
test_ten (test_orders.Checks.test_ten) ... ok

----------------------------------------------------------------------
Ran 3 tests in 0.000s

OK
Добро пожаловать! Планетарий
1500 RUB
```

## Журнал Git

```text
git init -b master
Initialized empty Git repository in <project>/.git/
git config user.name MyPythonProject-orbit-dec24

git config user.email training@example.invalid

git config core.autocrlf false

git remote add origin https://github.com/artem52qwe/MyPythonProject-orbit-dec24.git

git add example.py

git commit -m "Initial commit"
[master (root-commit) e02c8bd] Initial commit
 1 file changed, 0 insertions(+), 0 deletions(-)
 create mode 100644 example.py
git push -u origin master
branch 'master' set up to track 'origin/master'.
To https://github.com/artem52qwe/MyPythonProject-orbit-dec24.git
 * [new branch]      master -> master
git add example.py

git commit -m "Applied PEP 8"
[master 54d339d] Applied PEP 8
 1 file changed, 6 insertions(+)
git add .

git commit -m "Document setup and enable Git integration"
[master d41d737] Document setup and enable Git integration
 6 files changed, 27 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 .idea/vcs.xml
 create mode 100644 .vscode/settings.json
 create mode 100644 README.md
 create mode 100644 main.py
 create mode 100644 requirements.txt
git push origin master
To https://github.com/artem52qwe/MyPythonProject-orbit-dec24.git
   e02c8bd..d41d737  master -> master
git switch -c codex/orders
Switched to a new branch 'codex/orders'
git add orders.py

git commit -m "Register orders and reject duplicate codes"
[codex/orders a407941] Register orders and reject duplicate codes
 1 file changed, 12 insertions(+)
 create mode 100644 orders.py
git push -u origin HEAD
branch 'codex/orders' set up to track 'origin/codex/orders'.
remote: 
remote: Create a pull request for 'codex/orders' on GitHub by visiting:        
remote:      https://github.com/artem52qwe/MyPythonProject-orbit-dec24/pull/new/codex/orders        
remote: 
To https://github.com/artem52qwe/MyPythonProject-orbit-dec24.git
 * [new branch]      HEAD -> codex/orders
git switch master
Your branch is up to date with 'origin/master'.
Switched to branch 'master'
git merge --no-ff codex/orders -m "Merge order register"
Merge made by the 'ort' strategy.
 orders.py | 12 ++++++++++++
 1 file changed, 12 insertions(+)
 create mode 100644 orders.py
git push origin master
To https://github.com/artem52qwe/MyPythonProject-orbit-dec24.git
   d41d737..7d734e6  master -> master
git switch -c codex/tariff
Switched to a new branch 'codex/tariff'
git add .

git commit -m "Calculate tariff and check invalid quantities"
[codex/tariff dde812d] Calculate tariff and check invalid quantities
 3 files changed, 30 insertions(+)
 create mode 100644 tariff.py
 create mode 100644 test_orders.py
git push -u origin HEAD
branch 'codex/tariff' set up to track 'origin/codex/tariff'.
remote: 
remote: Create a pull request for 'codex/tariff' on GitHub by visiting:        
remote:      https://github.com/artem52qwe/MyPythonProject-orbit-dec24/pull/new/codex/tariff        
remote: 
To https://github.com/artem52qwe/MyPythonProject-orbit-dec24.git
 * [new branch]      HEAD -> codex/tariff
git add test_orders.py

git commit -m "Cover ten units after self-review"
[codex/tariff ef8fa7b] Cover ten units after self-review
 1 file changed, 3 insertions(+)
git push
To https://github.com/artem52qwe/MyPythonProject-orbit-dec24.git
   dde812d..ef8fa7b  codex/tariff -> codex/tariff

git switch master
Your branch is up to date with 'origin/master'.
Switched to branch 'master'
git pull --ff-only
Updating 7d734e6..183884a
Fast-forward
 main.py        |  5 +++++
 tariff.py      |  5 +++++
 test_orders.py | 23 +++++++++++++++++++++++
 3 files changed, 33 insertions(+)
 create mode 100644 tariff.py
 create mode 100644 test_orders.py
From https://github.com/artem52qwe/MyPythonProject-orbit-dec24
   7d734e6..183884a  master     -> origin/master
git log --oneline --graph --all
*   183884a Merge pull request #1 from artem52qwe/codex/tariff
|\  
| * ef8fa7b Cover ten units after self-review
| * dde812d Calculate tariff and check invalid quantities
|/  
*   7d734e6 Merge order register
|\  
| * a407941 Register orders and reject duplicate codes
|/  
* d41d737 Document setup and enable Git integration
* 54d339d Applied PEP 8
* e02c8bd Initial commit

git switch -c new_branch
Switched to a new branch 'new_branch'
git add example-input.txt

git commit -m "Add sample input"
[new_branch 9cf8c03] Add sample input
 1 file changed, 1 insertion(+)
 create mode 100644 example-input.txt
git rm example-input.txt
rm 'example-input.txt'
git add README.md

git commit -m "Move input example into README"
[new_branch 435328b] Move input example into README
 2 files changed, 3 insertions(+), 1 deletion(-)
 delete mode 100644 example-input.txt
git switch master
Your branch is up to date with 'origin/master'.
Switched to branch 'master'
git merge --no-ff new_branch -m "Integrate documentation"
Merge made by the 'ort' strategy.
 README.md | 3 +++
 1 file changed, 3 insertions(+)
git push origin master
To https://github.com/artem52qwe/MyPythonProject-orbit-dec24.git
   183884a..b1ce4e2  master -> master
```

## Заключение

История разделяет регистрацию, расчёт и документацию. Три автоматических теста проходят. Для следующего выпуска стоит хранить заказы между запусками и добавить независимую проверку изменений.
