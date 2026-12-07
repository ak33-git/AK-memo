# clipreplace

macOSのクリップボード内の文字列を置換するツール。
個人情報を含むターミナルのログなどを簡単に匿名化するために作成した。

## ファイル構成

```text
clipreplace/
├── clipreplace
├── clipreplace.conf
└── README.md
```

## 前提条件

- OS：macOS
- シェル：zsh
- Python 3が利用可能であること
- ~/.local/bin が存在し、PATHに登録されていること
- 管理者権限：不要

外部ライブラリのインストールは不要。

## 導入手順

clipreplaceディレクトリで以下の作業を行う。

### 1. 現在の権限を確認

```bash
ls -l
```

### 2. 所有者に実行権限を付与

```bash
chmod u+x clipreplace
```

### 3. 現在のPATHを確認

```bash
print -l -- $path
```

~/.local/bin が登録されていることを確認する。

### 4. シンボリックリンクを作成

```bash
ln -s "$PWD/clipreplace" "$HOME/.local/bin/clipreplace"
```

既存のPATHを利用するため、PATHの変更は不要。

シンボリックリンクを利用することで、元ファイルの変更が
そのままコマンドに反映される。

### 5. コマンドの参照先を確認

```bash
command -v clipreplace
```

~/.local/bin/clipreplace の絶対パスが表示されれば成功。

## 操作方法

### 登録済みのルールで置換

```bash
clipreplace
```

### 一時的な文字列置換

```bash
clipreplace apple orange
```

### 置換ルールの登録・更新

```bash
clipreplace -s apple orange
```

### 置換ルールの削除

```bash
clipreplace -d apple
```

### ヘルプの表示

```bash
clipreplace -h
```

## 設定ファイル

clipreplace.conf に置換ルールを保存する。

置換前の文字列と置換後の文字列をタブ区切りで記述する。
複数のルールは上から順番に適用される。

個人情報を登録した設定ファイルは公開しないこと。

## 参考資料

- [GNU Coreutils - ln invocation](https://www.gnu.org/software/coreutils/manual/html_node/ln-invocation.html)
- [Python - str.replace](https://docs.python.org/ja/3/library/stdtypes.html#str.replace)
- [Python - pathlib.Path.resolve](https://docs.python.org/ja/3/library/pathlib.html#pathlib.Path.resolve)

## 動作確認

別のディレクトリに移動して以下を実行する。

```bash
clipreplace -h
```

ヘルプが表示されることを確認する。

次に、apple banana apple をクリップボードにコピーし、
以下のコマンドを手入力で実行する。

```bash
clipreplace apple orange
```

クリップボードの内容が orange banana orange になれば成功。