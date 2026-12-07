
Set shell = CreateObject("WScript.Shell")
Set fso = CreateObject("Scripting.FileSystemObject")

projectPath = fso.GetParentFolderName(WScript.ScriptFullName)

shell.CurrentDirectory = projectPath

pythonPath = projectPath & "\.venv\Scripts\pythonw.exe"
scriptPath = projectPath & "\main.py"

shell.Run """" & pythonPath & """ """ & scriptPath & """", 0, False
