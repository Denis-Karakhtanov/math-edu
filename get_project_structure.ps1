function Get-ProjectStructure {
    param(
        [string]$Path = ".",
        [string]$OutputFile = "project_analysis.txt"
    )
    
    # Очищаем выходной файл
    "" | Out-File -FilePath $OutputFile -Encoding UTF8

    # Функция для получения дерева каталогов
    function Get-Tree {
        param($Directory, $Indent = "")
        $items = Get-ChildItem $Directory | Where-Object { 
            $_.Name -notlike "venv*" -and $_.FullName -notmatch "\\venv\\?"
        }
        
        $count = $items.Count
        for ($i = 0; $i -lt $count; $i++) {
            $item = $items[$i]
            $isLast = ($i -eq $count - 1)
            
            if ($item.PSIsContainer) {
                "$Indent$(if ($isLast) {'└── '} else {'├── '})$($item.Name)/" | Out-File -FilePath $OutputFile -Encoding UTF8 -Append
                Get-Tree -Directory $item.FullName -Indent "$Indent$(if ($isLast) {'    '} else {'│   '})"
            } else {
                "$Indent$(if ($isLast) {'└── '} else {'├── '})$($item.Name)" | Out-File -FilePath $OutputFile -Encoding UTF8 -Append
            }
        }
    }

    # Записываем дерево проекта
    "ДЕРЕВО ПРОЕКТА:" | Out-File -FilePath $OutputFile -Encoding UTF8 -Append
    "==============" | Out-File -FilePath $OutputFile -Encoding UTF8 -Append
    Get-Tree -Directory $Path

    # Записываем содержимое файлов
    "`n`nСОДЕРЖАНИЕ ФАЙЛОВ:" | Out-File -FilePath $OutputFile -Encoding UTF8 -Append
    "==================" | Out-File -FilePath $OutputFile -Encoding UTF8 -Append

    $files = Get-ChildItem -Recurse -File -Exclude "venv*" | Where-Object { 
        $_.FullName -notmatch "\\venv\\?" -and
        $_.Extension -notmatch "\.(exe|dll|png|jpg|jpeg|gif|bmp|ico|zip|rar|7z|pdf|docx|xlsx|pptx|pyc|__pycache__)$" -and
        $_.Length -lt 2MB  # Исключаем большие файлы
    }

    foreach ($file in $files) {
        "`n" | Out-File -FilePath $OutputFile -Encoding UTF8 -Append
        "ФАЙЛ: $($file.FullName)" | Out-File -FilePath $OutputFile -Encoding UTF8 -Append
        "=" * ("ФАЙЛ: $($file.FullName)".Length) | Out-File -FilePath $OutputFile -Encoding UTF8 -Append
        
        try {
            $content = Get-Content -Path $file.FullName -Raw -Encoding UTF8 -ErrorAction Stop
            if ($content.Length -gt 10000) {
                "[ФАЙЛ СЛИШКОМ БОЛЬШОЙ, ПОКАЗАНЫ ПЕРВЫЕ 10000 СИМВОЛОВ]" | Out-File -FilePath $OutputFile -Encoding UTF8 -Append
                $content.Substring(0, [Math]::Min(10000, $content.Length)) | Out-File -FilePath $OutputFile -Encoding UTF8 -Append
            } else {
                $content | Out-File -FilePath $OutputFile -Encoding UTF8 -Append
            }
        }
        catch {
            "[НЕ УДАЛОСЬ ПРОЧИТАТЬ ФАЙЛ: $($_.Exception.Message)]" | Out-File -FilePath $OutputFile -Encoding UTF8 -Append
        }
    }

    Write-Host "Анализ проекта завершен. Результат в файле: $OutputFile" -ForegroundColor Green
}

# Запускаем функцию
Get-ProjectStructure -Path "." -OutputFile "project_analysis.txt"