. "$PSScriptRoot\location.ps1"
$blender = if ($env:JZ_BLENDER) { $env:JZ_BLENDER } else { 'D:\blender\blender.exe' }
& $blender -b --factory-startup --python-exit-code 1 -P scripts/scene.py *>preview/log.txt
if($LASTEXITCODE){Get-Content preview/log.txt -Tail 20; exit 1}
ffmpeg -loglevel error -y -framerate 24 -i preview/%04d.jpg -vcodec libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart preview/axis.mp4

