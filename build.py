from features import features
from pathlib import Path
import subprocess, shutil
root=Path(__file__).resolve().parent
apps=[
('proxmox','Proxmox','Virtualization','See which hosts and guests are running across your Proxmox VE cluster.','Inspect a guest','Compare CPU, memory and disk history for a virtual machine or LXC container.','VM 104|CPU  26%|Memory  4 GB','Manage power','Grant access per guest to start, reboot or gracefully shut down a machine.','VM 104|Reboot|Shut down'),
('home-assistant','Home','Home Assistant','Check room conditions, energy use and devices around the house.','Follow energy use','Compare current power draw with the energy your home has used today.','Power|426 W|Today  6.2 kWh','Check the lights','See which lights and switches are on and find devices that have gone offline.','Lights|Kitchen   On|Hall   Off'),
('uptime-kuma','Kuma','Uptime Kuma','Spot outages across your Uptime Kuma monitors.','Review a service','Check response times, uptime and recent changes in status.','Web server|42 ms|99.98% uptime','Catch expiring certificates','Find certificates with two weeks or less left before renewal.','Certificates|example.org|9 days left'),
('unifi','UniFi','Networking','Browse access points, switches and connected clients.','Trace a connection','Find wireless clients by access point and check the strength of their signal.','Office AP|Laptop|−54 dBm','Check a switch','Inspect uptime, memory use and power delivery by port.','Switch|Port 3|PoE  8 W'),
('pbs','Backup','Proxmox Backup Server','Find overdue backups and check your latest snapshots.','Inspect a snapshot','Look up the datastore, guest ID and last verification.','Guest 104|Store 01|Verified','Start a backup','With a grant for the guest, launch a backup and follow its progress.','Guest 104|Backing up|Running'),
('prometheus','Prometheus','Metrics','Investigate firing alerts and failed scrapes.','Find failed targets','Compare the share of responding targets across jobs and open the failures.','Node exporter|90% up|1 failed','Read an alert','Check the summary and severity before opening a dashboard.','Firing|Disk space low|Warning'),
('ollama','Ollama','Local AI','See which models are loaded and how busy your GPU is.','Compare models','Inspect disk size, quantization and GPU memory use for each model.','Model details|Q4_K_M|4.8 GB','Watch inference','Track GPU temperature and generation speed over the last hour.','GPU|63 °C|32 tokens/s'),
('adsb','ADS-B','Aircraft tracking','Find the closest, highest or fastest plane picked up by your receiver.','Follow a flight','Open a callsign to check altitude, speed, track and squawk.','ACA 218|32,000 ft|446 kt','Check reception','See how many messages your receiver picks up each minute.','Receiver|1,260|messages/min'),
('2fauth','2FAuth','Authentication','Sync accounts from your own 2FAuth server to a Forerunner 170. Read the security disclosure before syncing.','Pick an account','Open an account to see its time-based code and remaining lifetime.','otp','Use codes offline','Once synced, the watch generates codes locally without a phone connection.','offline'),
('vaultwarden','Vaultwarden','Developer preview','A read-only vault viewer in development for the Forerunner 170. All screens show planned features.','Browse folders','The planned browser groups logins by folder and gives favourites their own view.','Folders|Work|Personal','View a login','The proposed offline view shows saved login details without editing the vault.','Example.org|demo@example.org|••••••••')]
github='https://github.com/willtheorangeguy/'
def page(path,title,body,p=''):
    path.mkdir(exist_ok=True)
    (path/'index.html').write_text(f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<script src="{p}theme.js"></script><link rel="stylesheet" href="{p}theme.css"><title>{title} · WristLab</title><link rel="stylesheet" href="{p}style.css">
<header><a class="brand" href="{p}index.html"><i></i>WristLab</a><nav><a href="{p}index.html#apps">Apps</a><a href="{p}index.html#tools">Tools</a><a href="{github}">GitHub ↗</a></nav></header>
<main>{body}</main><footer>Independent Connect IQ projects by <a href="{github}">willtheorangeguy ↗</a></footer>
<script src="{p}scroll.js"></script></html>""",encoding='utf8')
def watch(key,p='',screens=()):
    base='proxmox' if key in ('2fauth','vaultwarden') else key
    layers=''
    for n,s in enumerate(screens):
        if not s: continue
        if '|' in s:
            a,b,c=s.split('|')
            face=f'<small>{a}</small><strong>{b}</strong>{c}'
        else: face=f'<img src="{p}assets/{s}.png" alt="{s}">'
        layers+=f'<div class="face" data-frame="{n}">{face}</div>'
    return f'<div class="watch"><img class="case" src="{p}assets/garmin-{base}.png" alt="{key} on a Garmin watch">{layers}</div>'
cards=''
for key,name,category,summary,h1,t1,s1,h2,t2,s2 in apps:
    repo='garmin-'+key
    extra=key in ('2fauth','vaultwarden')
    title=name if extra else 'WristLab '+name
    first={'2fauth':'accounts','vaultwarden':'Vaultwarden|Favourites|Folders'}.get(key)
    docs=f'../guides/{key}/index.html' if extra else f'https://williamvdg.me/{repo}/'
    cards+=f'<a class="card" href="{key}/index.html"><div>{watch(key,screens=[first])}</div><small>{category}</small><h3>{name} <span>↗</span></h3></a>'
    actions=f'<div class="actions"><a class="button" href="{github}{repo}/releases">Download ↓</a><a href="{docs}">Docs ↗</a></div>'
    caption='2FAuth simulator' if key=='2fauth' else 'Illustrative preview' if extra else 'Simulator overview · Illustrated details'
    details = [(h1,t1,s1), (h2,t2,s2), *features[key]]
    total = len(details) + 1
    screens = [first, *(screen for _, _, screen in details)]
    if key == '2fauth':
        caption = 'Simulator captures · Illustrated menu'
    sections = [f'<section><small>{category} · 01 / {total:02}</small><h1>{title}</h1><p>{summary}</p>{actions}</section>']
    for number, (heading, copy, _) in enumerate(details, 2):
        links = actions if number == total else ''
        sections.append(f'<section><small>{number:02} / {total:02}</small><h2>{heading}</h2><p>{copy}</p>{links}</section>')
    page(root/key,title,f"""<article><aside>{watch(key,'../',screens)}<small>{caption}</small></aside>
    <div class="steps">{''.join(sections)}</div></article>
    <a class="back" href="../index.html#apps">← All apps</a>""",'../')
page(root,'Garmin apps',f"""<div class="hero"><div><small>Garmin Connect IQ</small><h1>Your homelab,<br>on your <em>wrist.</em></h1><p>Ten independent Garmin apps for checking your servers, smart home and more.</p><a class="button" href="#apps">Explore apps ↓</a></div>
<div class="showcase">{watch('proxmox')}</div></div>
<h2 id="apps">Watch apps <sup>10</sup></h2><div class="grid">{cards}</div>
<h2 id="tools">Companion tools</h2><div class="tools"><div><h3>WristLab Gateway</h3><p>Connect the eight WristLab apps to your services through a private HTTPS endpoint.</p><a href="{github}wristlab-gateway/releases">Releases ↗</a> · <a href="https://williamvdg.me/wristlab-gateway/">Docs ↗</a></div><div><h3>WristLab Core</h3><p>Shared source and build scripts for the eight WristLab apps.</p><a href="{github}wristlab-core">Source and build guide ↗</a></div></div>""")
for key in ('2fauth','vaultwarden'):
    project=root.parent/('garmin-'+key)
    dest=root/'manuals'/key
    if project.exists():
        shutil.copytree(project/'docs',dest/'docs',dirs_exist_ok=True)
        shutil.copy(project/'README.md',dest/'docs/index.md')
        for doc in ('PRIVACY.md','CONTRIBUTING.md'):
            if (project/doc).exists(): shutil.copy(project/doc,dest/'docs')
        for file in (dest/'docs').glob('*.md'):
            file.write_text(file.read_text(encoding='utf8').replace('#known-security-issues','#read-before-installing').replace('../scripts/sideload-settings','scripts/sideload-settings').replace('](scripts/sideload-settings',f']({github}garmin-{key}/tree/main/scripts/sideload-settings').replace('../README.md','index.md').replace('](docs/',']('),encoding='utf8')
        (dest/'mkdocs.yml').write_text(f'site_name: {apps[-2 if key=="2fauth" else -1][1]} for Garmin\nuse_directory_urls: false\n')
    subprocess.run(['mkdocs','build','-d',str(root/'guides'/key)],cwd=dest,check=True)


    for html in (root/'guides'/key).glob('*.html'):
        markup = html.read_text(encoding='utf8')
        markup = markup.replace('<head>', '<head><script src="../../theme.js"></script><link rel="stylesheet" href="../../theme.css">')
        markup = markup.replace('id="2fauth-for-garmin"', 'id="garmin-2fauth"').replace('#2fauth-for-garmin', '#garmin-2fauth')
        html.write_text(markup, encoding='utf8')

