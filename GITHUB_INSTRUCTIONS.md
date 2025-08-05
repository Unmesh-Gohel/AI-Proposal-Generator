# How to Upload This Project to GitHub

This guide provides the step-by-step Git commands to upload your "AI Proposal Generator" project to a new repository on GitHub.

Follow these instructions in your terminal, in the root directory of your project.

---

### **Step 1: Initialize a Git Repository**

First, you need to initialize a new Git repository in your project folder. This command creates a hidden `.git` directory where Git will track all your changes.

```bash
git init -b main
```
- `git init` initializes the repository.
- `-b main` creates the primary branch and names it `main`, which is the standard name.

---

### **Step 2: Add Files to Staging**

Next, you need to tell Git which files you want to track. The following command adds all the files in the current directory to the "staging area."

```bash
git add .
```
- `git add` is the command to add files.
- `.` is a shorthand that means "all files in the current directory."

**Note**: Your `.env` file, which contains your secret API key, should be listed in a `.gitignore` file. This prevents it from being uploaded to GitHub. If you don't have a `.gitignore` file, you should create one and add `.env` to it before running this step.

---

### **Step 3: Commit the Files**

A "commit" is like a snapshot of your staged files at a specific point in time. This command saves your staged changes to the local repository.

```bash
git commit -m "Initial commit: AI Proposal Generator"
```
- `git commit` creates the snapshot.
- `-m "..."` allows you to provide a descriptive commit message. A good message explains what you changed.

---

### **Step 4: Create a New Repository on GitHub**

Now, you need to create a place on GitHub's servers to store your project.

1.  Go to [GitHub.com](https://github.com) and log in.
2.  Click the **`+`** icon in the top-right corner and select **"New repository"**.
3.  Give your repository a name (e.g., `ai-proposal-generator`).
4.  Provide an optional description.
5.  **IMPORTANT**: Keep the repository **Public** or **Private** as you wish, but **do not** initialize it with a `README`, `.gitignore`, or `license` file. Your project already has these, and checking these boxes can cause conflicts.
6.  Click **"Create repository"**.

---

### **Step 5: Link Your Local Repository to GitHub**

After creating the repository, GitHub will show you a URL. You need to link your local Git repository to this remote one on GitHub.

Copy the URL from the GitHub page and run the following command. Make sure to replace `<repository_url>` with your actual URL.

```bash
git remote add origin <repository_url>
```
- `git remote add` links your local repo to a remote one.
- `origin` is the standard shorthand name for the remote URL.
- **Example**: `git remote add origin https://github.com/your-username/ai-proposal-generator.git`

---

### **Step 6: Push Your Code to GitHub**

Finally, "push" your committed code from your local machine up to your GitHub repository.

```bash
git push -u origin main
```
- `git push` uploads your changes.
- `-u origin main` sets the `main` branch of your local repo to track the `main` branch on the `origin` remote. You will only need to do this the first time you push. Future pushes can be done with just `git push`.

---

That's it! Your project is now on GitHub. You can refresh the GitHub page to see all your files.
