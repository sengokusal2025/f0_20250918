# Function Block f0 要件定義・仕様書

## 1. 概要

### 1.1 目的
本仕様書は、乱数生成Function Block (FB) "f0"の要件定義と実装仕様を定義する。

### 1.2 スコープ
- 指定数の乱数を生成
- 生成した乱数をCSV形式でファイル保存
- コマンドラインインターフェースの提供
- データ操作用ライブラリ関数の実装

## 2. システム構成

### 2.1 ファイル構成
```
f0/
├── data.csv           # 生成された乱数データ（出力フォルダに保存）
├── func.py           # メイン実行ファイル
├── lib.py            # ライブラリ関数群
├── main.py           # テストコード
├── README.md         # 使用方法ドキュメント
├── requirements.txt  # Python依存パッケージ
├── func.txt          # 抽象関数表現（出力フォルダに保存）
└── specification.md  # 本仕様書
```

### 2.2 実行環境
- Python 3.8以上
- 必要ライブラリ: requirements.txtに記載

## 3. 機能要件

### 3.1 乱数生成機能
- **機能ID**: FR-001
- **説明**: 指定された個数の整数乱数を生成する
- **入力**: 
  - 生成する乱数の個数（省略可、デフォルト: 5）
  - 乱数の範囲（デフォルト: 0-999）
- **出力**: 整数乱数のリスト
- **制約**: 
  - 乱数の個数は1以上
  - 整数値のみ対応

### 3.2 データ保存機能
- **機能ID**: FR-002
- **説明**: 生成した乱数をCSVファイルとして保存
- **入力**: 
  - 乱数リスト
  - 出力フォルダパス
- **出力**: data.csvファイル
- **データフォーマット**:
  ```
  data
  1
  3
  56
  23
  664
  ```
  - 1行目: ヘッダー"data"
  - 2行目以降: 各乱数値（1行に1つ）

### 3.3 データ読込機能
- **機能ID**: FR-003
- **説明**: 保存されたCSVファイルを読み込む
- **入力**: CSVファイルパス
- **出力**: 乱数リスト
- **エラー処理**: ファイルが存在しない場合は例外を発生

### 3.4 データ表示機能
- **機能ID**: FR-004
- **説明**: CSVファイルの内容を標準出力に表示
- **入力**: CSVファイルパス
- **出力**: コンソールへの出力

### 3.5 抽象関数出力機能
- **機能ID**: FR-005
- **説明**: 抽象関数表現をファイルに出力
- **出力**: func.txt
- **内容**: `y=f0()`

## 4. インターフェース仕様

### 4.1 コマンドラインインターフェース

#### 4.1.1 基本実行
```bash
python f0/func.py -o {output_folder}
```
- `-o, --output`: 出力フォルダパス（必須）
- デフォルトで5個の乱数を生成

#### 4.1.2 乱数個数指定
```bash
python f0/func.py -o {output_folder} -n {num}
```
- `-n, --number`: 生成する乱数の個数（オプション）

### 4.2 ライブラリ関数インターフェース (lib.py)

#### 4.2.1 generate_random_numbers
```python
def generate_random_numbers(count: int = 5, min_val: int = 0, max_val: int = 999) -> List[int]:
    """
    Generate a list of random integers
    
    Args:
        count: Number of random numbers to generate (default: 5)
        min_val: Minimum value (default: 0)
        max_val: Maximum value (default: 999)
    
    Returns:
        List of random integers
    """
```

#### 4.2.2 save_data_to_csv
```python
def save_data_to_csv(data: List[int], filepath: str) -> None:
    """
    Save random number list to CSV file
    
    Args:
        data: List of integers to save
        filepath: Output file path
    """
```

#### 4.2.3 load_data_from_csv
```python
def load_data_from_csv(filepath: str) -> List[int]:
    """
    Load data from CSV file
    
    Args:
        filepath: CSV file path
    
    Returns:
        List of integers from the file
    
    Raises:
        FileNotFoundError: If file doesn't exist
    """
```

#### 4.2.4 print_data_to_stdout
```python
def print_data_to_stdout(filepath: str) -> None:
    """
    Print CSV file contents to stdout
    
    Args:
        filepath: CSV file path
    """
```

#### 4.2.5 write_abstract_function
```python
def write_abstract_function(filepath: str) -> None:
    """
    Write abstract function representation to file
    
    Args:
        filepath: Output file path for func.txt
    """
```

## 5. 非機能要件

### 5.1 性能要件
- 10,000個までの乱数生成を1秒以内に完了

### 5.2 保守性
- コードは英語で記述
- ドキュメントとコメントは日本語で記述
- PEP 8に準拠したコーディング規約

### 5.3 エラーハンドリング
- 適切な例外処理の実装
- ユーザーフレンドリーなエラーメッセージ

## 6. テスト要件

### 6.1 単体テスト (main.py)
- 各ライブラリ関数の動作確認
- 正常系・異常系のテストケース
- データフォーマットの検証

### 6.2 統合テスト
- コマンドライン実行の確認
- ファイル入出力の確認
- 出力フォルダの作成確認

## 7. 納品物

1. **ソースコード**
   - func.py: メイン実行ファイル
   - lib.py: ライブラリ関数
   - main.py: テストコード

2. **ドキュメント**
   - README.md: 使用方法
   - requirements.txt: 依存パッケージリスト
   - specification.md: 本仕様書

3. **出力ファイル**（実行時生成）
   - data.csv: 乱数データ
   - func.txt: 抽象関数表現

## 8. 制約事項

- Python 3.8以上の環境が必要
- 出力フォルダは事前に存在しなくても自動作成される
- 既存のdata.csvファイルは上書きされる

## 9. 今後の拡張性

- 乱数の種類（整数以外）への対応
- 分布指定（正規分布、一様分布等）
- データ形式の拡張（JSON、XML等）
- GUI版の開発

## 10. 承認

| 役割 | 氏名 | 日付 |
|------|------|------|
| 作成者 | | |
| レビュー者 | | |
| 承認者 | | |

---
*Version 1.0.0*
*作成日: 2025年*