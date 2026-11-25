$ErrorActionPreference='Continue'
$root = "C:\Users\zhang\Documents\FieldProject\FuChunJiang_ReDian"
$src  = Join-Path $root "raw\extracted\model_dev_list"
$out  = Join-Path $root "raw\extracted\text"
New-Item -ItemType Directory -Force -Path $out | Out-Null
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
$docs = Get-ChildItem -Path $src -Recurse -Include *.doc,*.DOC | Where-Object { $_.Extension -eq '.doc' }
foreach ($d in $docs) {
  $name = [System.IO.Path]::GetFileNameWithoutExtension($d.Name) + ".doc.txt"
  $dst = Join-Path $out $name
  try {
    $doc = $word.Documents.Open($d.FullName, $false, $true)
    $doc.SaveAs2($dst, 7)
    $doc.Close(0)
    Write-Output ("OK  " + $d.Name + " -> " + $name)
  } catch { Write-Output ("ERR " + $d.Name + " " + $_.Exception.Message) }
}
$word.Quit()
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($word) | Out-Null
$xls = New-Object -ComObject Excel.Application
$xls.Visible = $false
$xls.DisplayAlerts = $false
$xlsFiles = Get-ChildItem -Path $src -Recurse -Include *.xls,*.XLS
foreach ($x in $xlsFiles) {
  $name = [System.IO.Path]::GetFileNameWithoutExtension($x.Name) + ".xlsx"
  $dst = Join-Path $out $name
  try {
    $wb = $xls.Workbooks.Open($x.FullName, 0, $true)
    $wb.SaveAs($dst, 51)
    $wb.Close($false)
    Write-Output ("OK  " + $x.Name + " -> " + $name)
  } catch { Write-Output ("ERR " + $x.Name + " " + $_.Exception.Message) }
}
$xls.Quit()
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($xls) | Out-Null
