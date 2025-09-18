"""
テストコード
各ライブラリ関数の動作確認と統合テスト
"""

import os
import tempfile
import shutil
from lib import (
    generate_random_numbers,
    save_data_to_csv,
    load_data_from_csv,
    print_data_to_stdout,
    write_abstract_function
)


def test_generate_random_numbers():
    """
    乱数生成関数のテスト
    """
    print("=== generate_random_numbers のテスト ===")

    # 正常系テスト：デフォルト引数
    numbers = generate_random_numbers()
    print(f"デフォルト（5個）: {numbers}")
    assert len(numbers) == 5
    assert all(0 <= n <= 999 for n in numbers)

    # 正常系テスト：カスタム引数
    numbers = generate_random_numbers(3, 10, 50)
    print(f"カスタム（3個, 10-50）: {numbers}")
    assert len(numbers) == 3
    assert all(10 <= n <= 50 for n in numbers)

    # 異常系テスト：不正な個数
    try:
        generate_random_numbers(0)
        assert False, "例外が発生するべき"
    except ValueError as e:
        print(f"期待される例外: {e}")

    print("OK generate_random_numbers テスト完了\n")


def test_csv_operations():
    """
    CSV操作関数のテスト
    """
    print("=== CSV操作のテスト ===")

    # テスト用の一時ディレクトリ作成
    with tempfile.TemporaryDirectory() as temp_dir:
        csv_path = os.path.join(temp_dir, 'test_data.csv')

        # テストデータ
        test_data = [1, 3, 56, 23, 664]

        # 保存テスト
        save_data_to_csv(test_data, csv_path)
        print(f"データを保存: {test_data}")

        # ファイル存在確認
        assert os.path.exists(csv_path)

        # 読込テスト
        loaded_data = load_data_from_csv(csv_path)
        print(f"読み込んだデータ: {loaded_data}")
        assert loaded_data == test_data

        # 表示テスト
        print("標準出力への表示:")
        print_data_to_stdout(csv_path)

        # 異常系テスト：存在しないファイル
        try:
            load_data_from_csv("nonexistent.csv")
            assert False, "例外が発生するべき"
        except FileNotFoundError as e:
            print(f"期待される例外: {e}")

    print("OK CSV操作テスト完了\n")


def test_abstract_function():
    """
    抽象関数出力のテスト
    """
    print("=== 抽象関数出力のテスト ===")

    with tempfile.TemporaryDirectory() as temp_dir:
        func_path = os.path.join(temp_dir, 'func.txt')

        # 抽象関数ファイル作成
        write_abstract_function(func_path)

        # ファイル存在確認
        assert os.path.exists(func_path)

        # 内容確認
        with open(func_path, 'r', encoding='utf-8') as f:
            content = f.read()
        print(f"func.txtの内容: '{content}'")
        assert content == 'y=f0()'

    print("OK 抽象関数出力テスト完了\n")


def test_integration():
    """
    統合テスト：完全なワークフロー
    """
    print("=== 統合テスト ===")

    with tempfile.TemporaryDirectory() as output_dir:
        # 乱数生成
        count = 10
        numbers = generate_random_numbers(count)
        print(f"生成した乱数（{count}個）: {numbers}")

        # CSV保存
        csv_path = os.path.join(output_dir, 'data.csv')
        save_data_to_csv(numbers, csv_path)

        # 抽象関数出力
        func_path = os.path.join(output_dir, 'func.txt')
        write_abstract_function(func_path)

        # ファイル存在確認
        assert os.path.exists(csv_path)
        assert os.path.exists(func_path)

        # データ整合性確認
        loaded_numbers = load_data_from_csv(csv_path)
        assert loaded_numbers == numbers

        print(f"出力ディレクトリ: {output_dir}")
        print("ファイル一覧:")
        for file in os.listdir(output_dir):
            print(f"  - {file}")

    print("OK 統合テスト完了\n")


def main():
    """
    全てのテストを実行
    """
    print("Function Block f0 テスト開始\n")

    try:
        test_generate_random_numbers()
        test_csv_operations()
        test_abstract_function()
        test_integration()

        print("=== 全てのテストが正常に完了しました ===")

    except Exception as e:
        print(f"テスト失敗: {e}")
        raise


if __name__ == "__main__":
    main()