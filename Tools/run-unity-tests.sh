#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
version=$(awk '/^m_EditorVersion: / {print $2}' ProjectSettings/ProjectVersion.txt)
editor="${UNITY_EDITOR_PATH:-$HOME/Unity/Hub/Editor/$version/Editor/Unity}"
[[ -x "$editor" ]] || { echo "Unity $version required at $editor"; exit 1; }
[[ ! -e Temp/UnityLockfile ]] || { echo "Project already open"; exit 1; }
results=$(mktemp -d)
echo "Unity test results in $results"

run_suite() {
    local mode=$1 assemblies=$2
    shift 2
    if ! "$@" "$editor" -batchmode -projectPath "$PWD" -runTests -testPlatform "$mode" \
        -assemblyNames "$assemblies" -testResults "$results/$mode.xml" -logFile "$results/$mode.log"; then
        tail -80 "$results/$mode.log"
        return 1
    fi
    python3 - "$results/$mode.xml" "$assemblies" <<'PY'
import sys
import xml.etree.ElementTree as ET
root = ET.parse(sys.argv[1]).getroot()
ran = {s.get('name').removesuffix('.dll') for s in root.iter('test-suite')
       if s.get('type') == 'Assembly' and int(s.get('passed', 0))}
missing = set(sys.argv[2].split(';')) - ran
print(sys.argv[1], root.get('result'), root.get('passed'), 'passed')
if missing or root.get('result') != 'Passed':
    raise SystemExit(f'Check failed. Assemblies without passing tests: {sorted(missing)}')
PY
}

# Let MCP restore ignored NuGet DLLs during first import only.
run_suite EditMode Dreamy.Template.Editor.Tests env -u CI -u GITHUB_ACTIONS -u TF_BUILD -u UNITY_MCP_DISABLE
run_suite PlayMode 'Dreamy.Template.PlayMode.Tests;Dreamy.UI.Input.PlayMode.Tests;Dreamy.UI.Presentation.PlayMode.Tests;Dreamy.Feedback.Dotween.Tests.PlayMode;Dreamy.Feedback.Sample.Tests' env UNITY_MCP_DISABLE=1
