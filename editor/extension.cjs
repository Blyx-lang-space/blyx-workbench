const vscode = require("vscode");
const packages = require("./catalog.json");

exports.activate = (context) => {
    context.subscriptions.push(vscode.commands.registerCommand("blyxWorkbench.browse", async () => {
        const choices = packages.map(p => ({
            label: p.title, description: p.kind + " · " + p.group,
            detail: p.slug + " — " + p.description, slug: p.slug,
        }));
        const item = await vscode.window.showQuickPick(choices, {
            title: "Blyx Workbench", placeHolder: "Find a framework or library",
            matchOnDescription: true, matchOnDetail: true,
        });
        if (!item) return;
        const action = await vscode.window.showQuickPick(["Open Blyx source", "Read package guide", "Copy Nest install command"], {title: item.label});
        if (!action) return;
        if (action === "Copy Nest install command") {
            await vscode.env.clipboard.writeText("nest add " + item.slug + "@0.1.0");
            await vscode.window.showInformationMessage("Copied the Nest command for " + item.label);
            return;
        }
        const file = action === "Read package guide" ? "README.md" : item.slug + ".blyx";
        const uri = vscode.Uri.joinPath(context.extensionUri, "packages", item.slug, file);
        const doc = await vscode.workspace.openTextDocument(uri);
        await vscode.window.showTextDocument(doc);
    }));
};
