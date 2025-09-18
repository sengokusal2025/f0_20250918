"""
乱数生成Function Block f0
メイン実行ファイル - コマンドラインインターフェースを提供
"""

import argparse
import os
import sys
from lib import generate_random_numbers, save_data_to_csv, write_abstract_function


def main():
    """
    メイン関数：コマンドライン引数を解析し、乱数生成処理を実行
    """
    parser = argparse.ArgumentParser(
        description='乱数生成Function Block f0',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    parser.add_argument(
        '-o', '--output',
        required=True,
        help='出力フォルダパス（必須）'
    )

    parser.add_argument(
        '-n', '--number',
        type=int,
        default=5,
        help='生成する乱数の個数（デフォルト: 5）'
    )

    try:
        args = parser.parse_args()

        # 引数検証
        if args.number < 1:
            print("エラー: 乱数の個数は1以上である必要があります", file=sys.stderr)
            sys.exit(1)

        # 出力フォルダの作成
        os.makedirs(args.output, exist_ok=True)

        # 乱数生成
        print(f"{args.number}個の乱数を生成中...")
        random_numbers = generate_random_numbers(args.number)

        # CSV保存
        csv_filepath = os.path.join(args.output, 'data.csv')
        save_data_to_csv(random_numbers, csv_filepath)
        print(f"乱数データを保存しました: {csv_filepath}")

        # 抽象関数表現の出力
        func_filepath = os.path.join(args.output, 'func.txt')
        write_abstract_function(func_filepath)
        print(f"抽象関数表現を保存しました: {func_filepath}")

        # 生成された乱数の表示
        print("\n生成された乱数:")
        print("data")
        for number in random_numbers:
            print(number)

        print(f"\n処理が完了しました。出力フォルダ: {args.output}")

    except Exception as e:
        print(f"エラーが発生しました: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()