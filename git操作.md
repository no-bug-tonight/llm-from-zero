## 1. 第一次使用 Git 的基础配置

Git 提交记录里会保存提交人的名字和邮箱。

```shell
# 设置全局用户名
git config --global user.name "你的名字"

# 设置全局邮箱
git config --global user.email "你的邮箱"

# 查看全局配置
git config --global --list
```

注意：

```shell
user.name   # 提交显示名，可以是中文
user.email  # 提交邮箱，建议和 GitHub/GitLab 账号邮箱一致
```

如果只想给当前项目单独设置，不加 `--global`：

```shell
git config user.name "你的名字"
git config user.email "你的邮箱"
```

## 2. 开发中最常见的完整流程

### 2.1 克隆远程仓库

公司项目通常不是自己 `git init`，而是先从远程仓库克隆。

```shell
git clone git@github.com:用户名/仓库名.git
```

克隆后进入项目目录：

```shell
cd 仓库名
```

查看远程仓库地址：

```shell
git remote -v
```

通常远程仓库别名叫 `origin`。

### 2.2 同步最新主分支

开发新功能前，先切到主分支并拉取最新代码。

```shell
git switch main
git pull origin main
```

如果公司主分支叫 `master`，则使用：

```shell
git switch master
git pull origin master
```

### 2.3 从主分支创建自己的开发分支

```shell
git switch -c dev
```

`-c` 表示 create，意思是创建并切换到新分支。

公司里分支名通常会写得更具体，例如：

```shell
git switch -c feature/login
git switch -c fix/user-name-error
git switch -c feature/llm-rag-demo
```

如果本地已经有这个分支，不要加 `-c`，直接切换：

```shell
git switch dev
```

### 2.4 写代码后查看状态

```shell
git status
```

常见状态：

```text
Untracked files            新文件，还没有被 Git 追踪
Changes not staged         文件改了，但还没放入暂存区
Changes to be committed    已经 git add，等待 commit
nothing to commit          没有需要提交的内容
```

### 2.5 查看改了什么

查看工作区和暂存区的差异：

```shell
git diff
git diff 文件名
```

查看暂存区和本地仓库 `HEAD` 的差异：

```shell
git diff --cached
git diff --cached 文件名
```

查看工作区和本地仓库 `HEAD` 的差异：

```shell
git diff HEAD
git diff HEAD 文件名
```

`diff` 中的符号含义：

```text
- 旧内容
+ 新内容
```

### 2.6 添加到暂存区

添加某个文件：

```shell
git add 文件名
```

添加当前目录下所有改动：

```shell
git add .
```

注意：`git add .` 中间有空格。

### 2.7 提交到本地仓库

推荐先 `git add`，再 `git commit`。

```shell
git add 文件名
git commit -m "清晰的提交说明"
```

例如：

```shell
git add test.py
git commit -m "新增用户登录校验"
```

如果已经 `git add .`：

```shell
git commit -m "完成 RAG 检索示例"
```

注意：`git commit` 提交的是暂存区，不会自动提交没有 `git add` 的工作区内容。

### 2.8 推送开发分支到远程仓库

第一次推送新分支时使用 `-u`：

```shell
git push -u origin dev
```

`-u` 表示建立本地分支和远程分支的关联。

第一次推送成功后，以后在这个分支上可以直接：

```shell
git push
git pull
```

如果远程别名不是 `origin`，要换成你的远程别名：

```shell
git remote -v
git push -u 远程别名 分支名
```

### 2.9 在 GitHub/GitLab 上发起 Pull Request

推送分支后，通常不要直接把代码合并进 `main`，而是在网页上创建 PR/MR：

```text
dev/feature 分支 -> main 分支
```

公司中常见流程：

```text
创建开发分支
写代码
提交 commit
推送分支
创建 Pull Request / Merge Request
同事 Code Review
通过测试
合并到 main
```

### 2.10 合并后同步本地主分支

PR 合并后，本地也要更新：

```shell
git switch main
git pull origin main
```

如果开发分支已经不需要，可以删除本地分支：

```shell
git branch -d dev
```

删除远程分支：

```shell
git push origin --delete dev
```

## 3. 分支常用命令

查看本地分支：

```shell
git branch
```

查看本地分支和远程跟踪分支：

```shell
git branch -a
```

查看当前分支：

```shell
git status
```

创建分支但不切换：

```shell
git branch dev
```

创建并切换分支：

```shell
git switch -c dev
```

切换已有分支：

```shell
git switch dev
```

旧命令也能用：

```shell
git checkout dev
```

查看分支提交图：

```shell
git log --oneline --graph --all
```

查看 `dev` 有、但 `main` 没有的提交：

```shell
git log --oneline main..dev
```

## 4. 合并分支和解决冲突

把 `dev` 合并进当前分支：

```shell
git merge dev
```

例如把 `dev` 合并到 `main`：

```shell
git switch main
git merge dev
```

如果出现冲突，流程是：

```shell
git status
# 打开冲突文件，手动修改
git add 冲突文件
git commit -m "解决合并冲突"
```

冲突文件里常见标记：

```text
<<<<<<< HEAD
当前分支的内容
=======
被合并分支的内容
>>>>>>> dev
```

解决冲突时要删除这些标记，只保留最终正确代码。

## 5. 远程仓库常用命令

查看远程仓库：

```shell
git remote -v
```

添加远程仓库：

```shell
git remote add origin git@github.com:用户名/仓库名.git
```

修改远程仓库地址：

```shell
git remote set-url origin git@github.com:用户名/仓库名.git
```

重命名远程仓库别名：

```shell
git remote rename 旧别名 新别名
```

删除远程仓库别名：

```shell
git remote remove origin
```

推送本地 `main` 到远程：

```shell
git push -u origin main
```

推送当前开发分支到远程：

```shell
git push -u origin 分支名
```

拉取远程分支内容：

```shell
git pull origin 分支名
```

只获取远程信息，不自动合并：

```shell
git fetch origin
```

## 6. SSH 推送 GitHub

生成 SSH key：

```shell
ssh-keygen -t ed25519 -C "你的邮箱"
```

查看公钥：

```shell
cat ~/.ssh/id_ed25519.pub
```

把公钥添加到 GitHub：

```text
GitHub -> Settings -> SSH and GPG keys -> New SSH key
Key type 选择 Authentication Key
```

测试 SSH：

```shell
ssh -T git@github.com
```

成功时会看到类似：

```text
Hi 用户名! You've successfully authenticated, but GitHub does not provide shell access.
```

如果使用 SSH，远程地址一般是：

```shell
git@github.com:用户名/仓库名.git
```

## 7. .gitignore 忽略文件

开发环境、编辑器配置、缓存文件通常不提交到 Git。

常见 `.gitignore`：

```gitignore
.idea/
.venv/
__pycache__/
.DS_Store
```

创建或追加忽略规则：

```shell
echo ".idea/" >> .gitignore
echo ".venv/" >> .gitignore
echo "__pycache__/" >> .gitignore
echo ".DS_Store" >> .gitignore
```

`.gitignore` 本身应该提交：

```shell
git add .gitignore
git commit -m "添加忽略规则"
```

注意：`.gitignore` 只能忽略还没有被 Git 追踪的文件。

如果文件已经被 Git 追踪，但想停止追踪并保留本地文件：

```shell
git rm --cached 文件名
git commit -m "停止追踪某文件"
```

如果是目录：

```shell
git rm -r --cached 目录名
git commit -m "停止追踪某目录"
```

## 8. 撤销和恢复常用命令

撤销工作区某个文件的修改：

```shell
git restore 文件名
```

把文件从暂存区撤回到工作区：

```shell
git restore --staged 文件名
```

撤回全部暂存区内容：

```shell
git restore --staged .
```

如果是还没有任何 commit 的新仓库，`git restore --staged .` 可能会失败，可以用：

```shell
git rm -r --cached .
```

删除已经被 Git 追踪的文件：

```shell
git rm 文件名
git commit -m "删除文件"
```

只从 Git 追踪中移除，但保留本地文件：

```shell
git rm --cached 文件名
git commit -m "停止追踪文件"
```

谨慎使用版本回退：

```shell
git reset --hard 提交ID
```

注意：`git reset --hard` 会丢弃工作区和暂存区改动，使用前先确认没有重要代码未保存。

## 9. 查看历史和提交详情

查看简洁提交历史：

```shell
git log --oneline
```

查看详细提交历史：

```shell
git log
```

查看提交图：

```shell
git log --oneline --graph --all
```

查看某次提交详情：

```shell
git show 提交ID
```

查看某次提交改了哪些文件：

```shell
git show --stat 提交ID
```

查看某个文件在 `HEAD` 中的内容：

```shell
git show HEAD:文件名
```

查看 HEAD 操作记录：

```shell
git reflog
```

只看最近几条：

```shell
git reflog -n 5
```

区别：

```text
git log             查看当前分支提交历史
git log --oneline   查看简洁版提交历史
git reflog          查看 HEAD 移动记录，可用于找回历史位置
```

## 10. Git 三个区域

```text
工作区 -> git add -> 暂存区 -> git commit -> 本地仓库 -> git push -> 远程仓库
```

含义：

```text
工作区：项目目录中能直接编辑、创建、删除的文件
暂存区：.git/index，执行 git add 后记录到这里
本地仓库：.git/objects、.git/refs 等，执行 git commit 后保存版本
远程仓库：GitHub/GitLab 上的仓库
```

查看当前项目目录，也就是工作区：

```shell
ls -a
```

查看 Git 内部目录：

```shell
ls -a .git/
```

常见 `.git` 内部文件：

```text
config   当前仓库配置，例如远程仓库地址
HEAD     当前所在分支
index    暂存区
objects  Git 版本数据库
refs     分支和标签指针
logs     操作记录
```

一般不要手动修改 `.git` 里面的文件。

## 11. 常见错误和修正

命令拼写错误：

```shell
git statu    # 错
git status   # 对

git breanch  # 错
git branch   # 对

git log --oneling  # 错
git log --oneline  # 对

git diff __cached  # 错
git diff --cached  # 对

git config --global user.emial  # 错
git config --global user.email  # 对
```

推送时找不到 `origin`：

```text
fatal: 'origin' does not appear to be a git repository
```

原因：当前仓库没有叫 `origin` 的远程别名。

查看远程别名：

```shell
git remote -v
```

如果没有远程别名，添加：

```shell
git remote add origin git@github.com:用户名/仓库名.git
```

如果远程别名不是 `origin`，推送时要使用真实别名：

```shell
git push -u 远程别名 分支名
```

推送被拒绝：

```text
rejected non-fast-forward
```

原因：远程仓库有本地没有的提交。

常见处理：

```shell
git pull origin 分支名
git push
```

如果本地仓库和远程仓库是分别初始化的，第一次合并可能需要：

```shell
git pull --no-rebase origin main --allow-unrelated-histories
```

## 12. 新项目自己初始化并推送到 GitHub

如果不是克隆公司项目，而是自己本地新建项目：

```shell
git init
git status
git add .
git commit -m "初始化项目"
```

添加远程仓库：

```shell
git remote add origin git@github.com:用户名/仓库名.git
```

推送主分支：

```shell
git push -u origin main
```

如果远程仓库已经有 README、LICENSE 等文件，先拉取再推送：

```shell
git pull --no-rebase origin main --allow-unrelated-histories
git push -u origin main
```

