# Gets a YouTube refresh token on your own computer, without OAuth Playground
# (Playground revokes its tokens after about 24 hours).
# Run in Windows PowerShell. Nothing is sent anywhere except to Google.
# The refresh token goes to your clipboard; paste it into the GitHub secret
# YT_REFRESH_TOKEN_UZ or YT_REFRESH_TOKEN_EN.

$id     = (Read-Host "Client ID").Trim()
$secret = (Read-Host "Client secret").Trim()
$scope  = [uri]::EscapeDataString("https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly")
$url    = "https://accounts.google.com/o/oauth2/v2/auth?client_id=$id&redirect_uri=http%3A%2F%2Flocalhost&response_type=code&scope=$scope&access_type=offline&prompt=consent"
Start-Process $url
Write-Host "Brauzerda kanalni tanlang va ruxsat bering. Keyin 'This site can't be reached' sahifasi ochiladi - bu normal."
$addr = Read-Host "O'sha sahifaning manzil satridagi butun manzilni shu yerga joylang"
$code = [uri]::UnescapeDataString((($addr -split 'code=')[-1] -split '&')[0])
$tok  = Invoke-RestMethod -Method Post -Uri "https://oauth2.googleapis.com/token" -Body @{
  code = $code; client_id = $id; client_secret = $secret
  redirect_uri = "http://localhost"; grant_type = "authorization_code" }
$ch = Invoke-RestMethod -Uri "https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true" -Headers @{ Authorization = "Bearer $($tok.access_token)" }
Write-Host ""
Write-Host ("Kanal: " + $ch.items[0].snippet.title) -ForegroundColor Green
Set-Clipboard $tok.refresh_token
Write-Host "Refresh token nusxalandi. GitHub secret'ga Ctrl+V bilan qo'ying." -ForegroundColor Green
