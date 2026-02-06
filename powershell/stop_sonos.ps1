# Stop Sonos Playback - PowerShell Solution
# No dependencies required - works on any Windows machine with PowerShell
#
# Usage:
#   .\stop_sonos.ps1                          # Stop all speakers listed below
#   .\stop_sonos.ps1 -SpeakerIPs "192.168.1.10","192.168.1.11"  # Stop specific speakers
#
# To find your speaker's IP:
#   Open the Sonos app -> Settings -> System -> tap the speaker

param(
    [string[]]$SpeakerIPs = @(
        # Add your Sonos speaker IPs here
        "192.168.1.XX"
        # "192.168.1.YY"
        # "192.168.1.ZZ"
    )
)

$soapBody = @"
<?xml version="1.0"?>
<s:Envelope xmlns:s="http://schemas.xmlsoap.org/soap/envelope/"
  s:encodingStyle="http://schemas.xmlsoap.org/soap/encoding/">
  <s:Body>
    <u:Stop xmlns:u="urn:schemas-upnp-org:service:AVTransport:1">
      <InstanceID>0</InstanceID>
    </u:Stop>
  </s:Body>
</s:Envelope>
"@

foreach ($ip in $SpeakerIPs) {
    try {
        Write-Host "Stopping Sonos speaker at $ip..."
        Invoke-WebRequest -Uri "http://${ip}:1400/MediaRenderer/AVTransport/Control" `
            -Method POST `
            -ContentType "text/xml; charset=utf-8" `
            -Headers @{ "SOAPAction" = '"urn:schemas-upnp-org:service:AVTransport:1#Stop"' } `
            -Body $soapBody `
            -TimeoutSec 5 | Out-Null
        Write-Host "  -> Stopped successfully."
    }
    catch {
        Write-Host "  -> Failed to stop speaker at ${ip}: $_" -ForegroundColor Red
    }
}

Write-Host "Done."
