from pathlib import Path
import hashlib,json,re,shutil,subprocess,zipfile
work=Path('C:/Users/karti/Documents/Codex/2026-11-28/referenced-chatgpt-conversation-this-is-an/work');out=work.parent/'outputs';portal=work/'cloudflare-downloads/public'
notes='''KRETIV v3.2 / BUILD 23 / DASHBOARD 26
30 November 2026

MOBILE SAVED-LOGIN REPAIR
The app now tries the existing encrypted device session before asking for the
secret code. An older local expiry can be refreshed only after the server
confirms that session is still valid. Temporary network/service failures keep
the saved credential and offer Retry saved sign-in. Revoked sessions and expired
sessions while offline do not unlock the workspace.

Sign-in inside the lock-screen pop-up now receives the native verification
reply in the correct frame. Verified same-person re-entry preserves unfinished
work. Login restore no longer interrupts typing when focus changes. Multiple
account helpers serialize encrypted storage operations, and an old in-flight
refresh cannot undo sign-out or replace a newer login.

INSTALL
Install v3.2 over your current Kretiv app. Do not uninstall or clear storage.
The package, APK signing certificate, encrypted storage names and permissions
are unchanged. The same private documents, tasks, chats and API connections
remain in place. No server access policy, login-code generation or cryptographic
key has been reset. The raw secret code is never retained or uploaded.

If a saved session was already revoked or has expired on the server, enter the
code once after updating. Subsequent normal opens reuse that verified session.
If offline, use Retry saved sign-in after reconnecting instead of repeatedly
pasting the code. A code is still required after explicit sign-out, a reset of
your account key, cleared app storage or loss of the device encryption key.

VERIFICATION
The production Android account logic was exercised with mocked storage and
transport: stale local expiry, fresh instance/restart, network and service
outages, incorrect identity replies, revocation, expired offline access,
concurrent sign-out and replacement sessions. Browser checks at 390px/1440px
use the real lock-screen/login scripts with top-frame native callbacks and
verify a single successful proof restores an unfinished draft. Startup restore
uses no new code entry. Existing secret-key, lock, hosted sync/file/PDF tests
pass. APK compilation, signature and archive checks also pass.

Physical Android installation and hardware Keystore behavior are not verified
on your phone yet. The earlier Google Play Protect harmful-app warning remains
unresolved. This repair is not Play Protect clearance; do not bypass warnings.

Deploy only after the approved v3.2 repair is published through the existing
private GitHub and Cloudflare build/update workflow. Signed dashboard 26 requires
native capability 23, supplied by this APK. Earlier phones can retrieve the
signed APK through the existing update path.

'''
(out/'KRETIV_LOGIN_REPAIR_3.2.txt').write_text(notes,encoding='utf8')
for name in ('README.txt','setup.txt','update.txt'):
 p=portal/name;s=p.read_text(encoding='utf8');p.write_text(notes+s,encoding='utf8')
p=portal/'index.html';p.write_text(re.sub(r'Version [0-9.]+</span>','Version 3.2</span>',p.read_text(encoding='utf8')),encoding='utf8')
for name,source in [('Kretiv_Desktop_Update.zip',work/'studio-next'),('Kretiv_Android_Source.zip',work/'android-updatable')]:
 with zipfile.ZipFile(out/name,'w',zipfile.ZIP_DEFLATED) as z:
  for file in source.rglob('*'):
   if file.is_file() and not any(part.startswith('.') or part in ('data','__pycache__','node_modules','build') for part in file.relative_to(source).parts) and file.suffix!='.pyc' and not file.name.startswith('test_'):
    z.write(file,('Kretiv_Studio_Web' if name.startswith('Kretiv_Desktop') else 'android-updatable')+'/'+file.relative_to(source).as_posix())
  z.writestr('KRETIV_LOGIN_REPAIR_3.2.txt',notes)
for name in ['Kretiv.apk','Kretiv_Desktop_Update.zip','Kretiv_Android_Source.zip']:
 with zipfile.ZipFile(out/name) as z:
  assert z.testzip() is None
  for entry in z.namelist():
   assert not entry.endswith(('.jks','.keystore','.dpapi')) and 'password.txt' not in entry
   assert not re.search(rb'kretiv1_[A-Za-z0-9_-]{80,}|klogin_[a-f0-9]{64}|nvapi-[A-Za-z0-9_-]{20,}|ep_[A-Za-z0-9_-]{16,}|sk-proj-[A-Za-z0-9_-]{12,}|AQ\.[A-Za-z0-9_-]{30,}|AIza[A-Za-z0-9_-]{30,}|kretiv_pub_[A-Za-z0-9_-]{40,}|ksync_[a-f0-9]{64}',z.read(entry)),entry
shutil.copy2(out/'Kretiv.apk',portal/'Kretiv_Studio_Auto_Update.apk');shutil.copy2(out/'Kretiv_Desktop_Update.zip',portal/'KretivStudio_Mailflare_Update.zip')
sha=hashlib.sha256((out/'Kretiv.apk').read_bytes()).hexdigest();(portal/'sha256.txt').write_text(sha+'  Kretiv.apk\n')
p=work/'cloudflare-downloads/test/site.test.cjs';s=p.read_text().replace("release.versionName,'3.1'","release.versionName,'3.2'").replace('release.versionCode,22','release.versionCode,23').replace('Version 3.1</span>','Version 3.2</span>');s=re.sub(r"assert.equal\(hash, '[a-f0-9]{64}'\);",f"assert.equal(hash, '{sha}');",s);p.write_text(s)
jdk=next((work/'android-tools/jdk').glob('*/bin/java.exe')).parent;classes=work/'update-feed/tools-classes';cp=str(classes)+';'+str(work/'android-tools/json-test.jar');key=work/'android-updatable/build/signing'
subprocess.run([str(jdk/'javac.exe'),'-encoding','UTF-8','-cp',cp,'-d',str(classes),str(work/'android-updatable/src/xyz/kretiv/studio/ApkManifest.java'),str(work/'update-feed/SignApkRelease.java')],check=True)
subprocess.run([str(jdk/'java.exe'),'-cp',cp,'SignApkRelease',str(key/'kretiv-local.jks'),str(key/'password.txt'),str(out/'Kretiv.apk'),'23','3.2',str(portal/'native-release.json')],check=True)
print(json.dumps({'version':'3.2','build':23,'sha256':sha,'size':(out/'Kretiv.apk').stat().st_size,'packagesAudited':True}))
