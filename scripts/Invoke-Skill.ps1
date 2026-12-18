<#
.SYNOPSIS
PowerShell runner for standalone skill repository hr-work-accident-occupational-safety.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/hr-work-accident-occupational-safety'
)

$ErrorActionPreference = 'Stop'
$SkillId = '057'
$SkillSlug = 'hr-work-accident-occupational-safety'
$RepoUrl = 'https://github.com/vbc-official/hr-work-accident-occupational-safety.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin vụ việc tai nạn'; Detail = 'Thời gian, địa điểm, diễn biến sơ bộ, mức độ thương tích, nhân chứng tại hiện trường.' },
    @{ Field = 'Hồ sơ y tế cấp cứu và điều trị'; Detail = 'Giấy chứng thương, hồ sơ bệnh án, Giấy ra viện, hóa đơn viện phí hợp lệ.' },
    @{ Field = 'Biên bản điều tra TNLĐ'; Detail = 'Biên bản điều tra TNLĐ cấp cơ sở hoặc của Đoàn điều tra cấp tỉnh/bộ (đối với TNLĐ nặng/chết người).' },
    @{ Field = 'Kết quả giám định y khoa'; Detail = 'Biên bản giám định mức suy giảm khả năng lao động của Hội đồng Giám định y khoa (GĐYK).' }
)
$Checklist = @(
    'Biên bản hiện trường, lời khai nhân chứng và Biên bản điều tra TNLĐ đúng mẫu Nghị định 39/2016/NĐ-CP.',
    'Bảng tính chi phí y tế, tiền lương trong thời gian điều trị và khoản bồi thường/trợ cấp doanh nghiệp chi trả.',
    'Bộ hồ sơ giới thiệu giám định y khoa và hồ sơ đề nghị hưởng chế độ TNLĐ-BNN nộp cơ quan BHXH.',
    'Quyết định chi trả chế độ và báo cáo tình hình TNLĐ định kỳ gửi Sở Lao động.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Quy trình giải quyết chế độ Tai nạn lao động và Bệnh nghề nghiệp'
            Category = 'Nhân sự, Lao động, Lương & BHXH 2026'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
