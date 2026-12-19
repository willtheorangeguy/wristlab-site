"""Additional app walkthroughs. Each entry contains a heading, copy and watch face."""
features = {
    'proxmox': [
        ('Find a guest', 'Open a host to browse its virtual machines and containers. Check the guest ID to tell similarly named machines apart.', 'East|LXC 105|Running'),
        ('Spot a restart', 'Check uptime after maintenance to see how long a guest has been running.', 'LXC 105|18 min|Uptime'),
        ('Check disk space', 'Compare disk history with the current reading to see whether a guest is steadily filling up.', 'VM 104|82% used|Disk'),
    ],
    'home-assistant': [
        ('Compare temperatures', 'With the optional sensor feed connected, compare indoor and outdoor readings before opening the windows.', 'Temperature|Inside  23 °C|Outside  18 °C'),
        ('Check humidity', 'Open Humidity to see how damp the air is inside and outside.', 'Humidity|Inside  45%|Outside  68%'),
        ('Find missing readings', 'Check Unavailable to see which devices have stopped reporting before relying on an old reading.', 'Unavailable|Hall sensor|1 device'),
    ],
    'uptime-kuma': [
        ('Find the outage', 'Open Down to narrow the list to monitors currently reporting a failure.', 'Down|Mail server|1 monitor'),
        ('Compare locations', 'Select a hostname in All monitors and compare peer readings to see whether the failure is isolated.', 'mail.example|East  Down|West  Up'),
        ('Count status changes', 'Changes 24h counts each transition. A service that went down and recovered once records two changes.', 'Changes 24h|2 changes|Mail server'),
    ],
    'unifi': [
        ('Find busy clients', 'Open Top traffic to see which clients moved the most data over the last five minutes.', 'Top traffic|Office PC|Last 5 min'),
        ('Check port traffic', 'Compare incoming traffic across supported switch ports to find the busiest connection.', 'Incoming|Port 3|84 Mbps'),
        ('Check device uptime', 'Look at uptime alongside memory use to see whether an access point recently restarted.', 'Office AP|12 days|Memory  34%'),
    ],
    'pbs': [
        ('Find overdue guests', 'Sort by oldest backup first. The gateway flags guests after 36 hours by default.', 'Overdue|Guest 108|42 hours'),
        ('Count restore points', 'Check the snapshot count alongside the last backup time to see how many restore points remain for a guest.', 'Guest 108|7 snapshots|Last  42h ago'),
        ('Check free space', 'Open Storage to compare free space across volumes before starting another backup.', 'Storage|216 GiB free|Store 01'),
    ],
    'prometheus': [
        ('Graph a query', 'Configure a custom PromQL query on the gateway to follow a metric specific to your setup.', 'Custom query|68%|Disk used'),
        ('Track sample rate', 'Open Database to check how many samples Prometheus is ingesting each second.', 'Database|1,240 /s|Samples'),
        ('Check database size', 'Compare the number of time series with the space occupied by stored blocks.', 'Database|82k series|Blocks  14 GB'),
    ],
    'ollama': [
        ('See loaded models', 'Open Loaded to see which installed models are currently in memory and how much VRAM each uses, when available.', 'Loaded|llama3.2|2.3 GB VRAM'),
        ('Count tokens', 'Compare the current generation speed with the total number of tokens produced over the last hour.', 'Tokens 1h|14,820|tokens'),
        ('Check model loads', 'Review the past hour’s load count to see how often Ollama has brought models into memory.', 'Loads 1h|6 loads|Last hour'),
    ],
    'adsb': [
        ('Find the nearest plane', 'Choose Closest to identify a nearby flight by its callsign when you hear a plane overhead.', 'Closest|WJA 412|8,500 ft'),
        ('Check the climb', 'Read vertical rate alongside altitude. A negative rate means the aircraft is descending.', 'WJA 412|−900 ft/min|Descending'),
        ('Identify an aircraft', 'Enable optional adsbdb lookups to see aircraft type and registration when a match is available.', 'Aircraft|B737|C-ABCD'),
    ],
    '2fauth': [
        ('Read longer codes', 'The watch supports eight-digit TOTP accounts as well as the more common six-digit format.', 'eight-digits'),
        ('Spot an expired code', 'The watch hides an expired code so you can tell when the previous number is no longer valid.', 'expired'),
        ('Refresh your accounts', 'After adding an account on the server, hold UP and choose Refresh accounts to sync before the next daily attempt.', 'Menu|Refresh|accounts'),
    ],
    'vaultwarden': [
        ('Reach favourites', 'The planned Favourites view would put frequently used logins together across folders.', 'Favourites|Example.org|Mail'),
        ('Browse offline', 'The proposed cache would keep synced login details available while the server is out of reach.', 'Offline|Saved logins|Work'),
        ('Lock the vault', 'The planned privacy lock would hide login details when you finish viewing an entry.', 'Vaultwarden|Locked|Privacy lock'),
    ],
}
