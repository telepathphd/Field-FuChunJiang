import io
ps = r'''$ErrorActionPreference="Continue"
$root = "C:\Users\zhang\Documents\FieldProject\FuChunJiang_ReDian"
$out  = Join-Path $root "raw\extracted\text"
New-Item -ItemType Directory -Force -Path $out | Out-Null
$f = Join-Path $root "raw\extracted\model_dev_list\模型开发清单收集\智慧电厂收集资料\3#炉\152J-SM1(Q)锅炉说明书.doc"
Write-Output ("EXISTS " + (Test-Path $f))
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
$doc = $word.Documents.Open($f, $false, $true)
Write-Output ("OPENED " + $doc.Name)
$dst = Join-Path $out "test.txt"
$doc.SaveAs2($dst, 7)
$doc.Close(0)
$word.Quit()
Write-Output "DONE"
'''
open('tools/test_conv.ps1','w',encoding='utf-8-sig').write(ps)
print('written')
