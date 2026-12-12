. "$PSScriptRoot\location.ps1"
$blender = if ($env:JZ_BLENDER) { $env:JZ_BLENDER } else { 'D:\blender\blender.exe' }
& $blender -b --factory-startup --python-exit-code 1 -P scripts/scene.py -- --finish *>preview/material.log
Get-Content preview/material.log -Tail 20

