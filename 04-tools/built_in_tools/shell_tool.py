from langchain_community.tools import ShellTool

# ShellTool runs real shell commands - only hand it to an agent you trust.
shell_tool = ShellTool()

results = shell_tool.invoke('whoami')

print(results)