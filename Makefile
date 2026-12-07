VENV = .venv2
BIN = $(VENV)/bin
PYTHON = $(BIN)/python3
MYPY_FLAGS = --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

.DEFAULT_GOAL := help

help: ## 使用できるコマンドを表示する
	@grep -E '^[a-zA-Z_-]+:.*## ' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*## "}; {printf "  %-12s %s\n", $$1, $$2}'

install: ## 仮想環境の構築/必要なファイルのダウンロード
	uv venv --python 3.10
	uv pip install flake8 mypy

run: ## プログラムを実行する
	uv run python <実行ファイル>

debug: ## pdbでデバッグ実行する
	uv run python -m pdb <ファイル>

clean: ## キャッシュを削除する
	rm -rf __pycache__ .mypy_cache .pytest_cache

fclean: clean ## キャッシュと仮想環境を削除する
	rm -rf $(VENV)

lint: ## flake8,mypyを使用する
	uv run flake8 *.py
	uv run mypy $(MYPY_FLAGS) *.py

lint-strict: ## mypy --strictでコードをチェックする
	uv run flake8 *.py
	uv run mypy --strict *.py

.PHONY: help install run debug clean fclean lint lint-strict
