# Function Block f0 - 乱数生成

乱数生成Function Block (FB) "f0"の実装です。指定数の乱数を生成し、CSV形式でファイル保存する機能を提供します。

## 機能

- 指定された個数の整数乱数を生成（デフォルト: 5個、範囲: 0-999）
- 生成した乱数をCSV形式でファイル保存
- CSVファイルの読み込みと表示
- 抽象関数表現の出力
- コマンドラインインターフェース

## 必要環境

- Python 3.8以上
- 標準ライブラリのみ使用（追加パッケージ不要）

## ファイル構成

```
f0/
├── func.py           # メイン実行ファイル
├── lib.py            # ライブラリ関数群
├── main.py           # テストコード
├── requirements.txt  # Python依存パッケージ
├── README.md         # 本ドキュメント
└── specification.md  # 仕様書
```

## 使用方法

### 基本実行

```bash
python func.py -o output_folder
```

- `-o, --output`: 出力フォルダパス（必須）
- デフォルトで5個の乱数を生成

### 乱数個数指定

```bash
python func.py -o output_folder -n 10
```

- `-n, --number`: 生成する乱数の個数（オプション）

### 使用例

```bash
# 5個の乱数を生成（デフォルト）
python func.py -o ./output

# 20個の乱数を生成
python func.py -o ./results -n 20
```

## 出力ファイル

実行すると以下のファイルが出力フォルダに生成されます：

### data.csv
生成された乱数データ
```csv
data
1
3
56
23
664
```

### func.txt
抽象関数表現
```
y=f0()
```

## テスト実行

```bash
python main.py
```

テストは以下の項目をカバーします：
- 乱数生成機能の動作確認
- CSV保存・読込機能の検証
- データ表示機能のテスト
- 抽象関数出力の確認
- 統合テスト

## ライブラリ関数

### generate_random_numbers
```python
def generate_random_numbers(count: int = 5, min_val: int = 0, max_val: int = 999) -> List[int]
```
指定された個数の乱数を生成

### save_data_to_csv
```python
def save_data_to_csv(data: List[int], filepath: str) -> None
```
乱数リストをCSVファイルに保存

### load_data_from_csv
```python
def load_data_from_csv(filepath: str) -> List[int]
```
CSVファイルからデータを読み込み

### print_data_to_stdout
```python
def print_data_to_stdout(filepath: str) -> None
```
CSVファイルの内容を標準出力に表示

### write_abstract_function
```python
def write_abstract_function(filepath: str) -> None
```
抽象関数表現をファイルに出力

## エラーハンドリング

- 乱数の個数が1未満の場合はエラー
- 存在しないCSVファイルの読み込み時はFileNotFoundError
- 出力フォルダが存在しない場合は自動作成

## 制約事項

- Python 3.8以上の環境が必要
- 整数値のみ対応
- 既存のdata.csvファイルは上書きされる

## ライセンス

このプロジェクトはFunction Block f0の要件定義・仕様書に基づいて実装されています。