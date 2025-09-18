# Function Block f0

## 概要

このプロジェクトは、指定された数の乱数を生成し、CSVファイルに保存する機能を提供します。

## フォルダ構成

```
f0/
 ├─ data.csv           # 出力データ
 ├─ func.py            # 実行用スクリプト (コマンドラインインターフェース)
 ├─ lib.py             # 乱数生成・保存・読み込みなどの関数群
 ├─ main.py            # テスト用メインスクリプト
 ├─ README.md          # 利用方法を記載
 ├─ requirements.txt   # 依存ライブラリ定義
 ├─ func.txt           # 抽象関数表現出力ファイル
 └─ specification.md   # 仕様書
```

## 実行方法

### デフォルト実行 (乱数5個)

```bash
python func.py -o {output_folder}
```

### 生成数を指定して実行

```bash
python func.py -o {output_folder} -n {num}
```

**引数:**

*   `-o`, `--output`: `data.csv`を保存する出力先フォルダを指定します。(必須)
*   `-n`, `--num`: 生成する乱数の数を指定します。(任意、デフォルト: 5)

## 出力例

### `data.csv`

```csv
data
234
789
12
567
890
```

### `func.txt`

```
y=f0()
```

## テスト

`lib.py`のユニットテストを実行するには、以下のコマンドを実行します。

```bash
python main.py
```
