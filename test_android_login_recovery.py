from pathlib import Path
import subprocess
work=Path('C:/Users/karti/Documents/Codex/2026-11-28/referenced-chatgpt-conversation-this-is-an/work')
root=Path(__file__).resolve().parent/'tmp/android-login-test';root.mkdir(parents=True,exist_ok=True)
stubs={
'android/content/Context.java':'''package android.content;public class Context{public static final int MODE_PRIVATE=0;public static final String NOTIFICATION_SERVICE="notification";public Context getApplicationContext(){return this;}public SharedPreferences getSharedPreferences(String n,int m){return null;}public Object getSystemService(String n){return new android.app.NotificationManager();}}''',
'android/content/SharedPreferences.java':'''package android.content;public interface SharedPreferences{boolean contains(String n);String getString(String n,String d);Editor edit();interface Editor{Editor putString(String n,String v);Editor remove(String n);boolean commit();}}''',
'android/app/NotificationManager.java':'''package android.app;public class NotificationManager{public void cancelAll(){}}''',
'android/util/Base64.java':'''package android.util;public class Base64{public static final int DEFAULT=0,NO_WRAP=2;public static byte[] decode(String s,int f){return java.util.Base64.getDecoder().decode(s);}public static String encodeToString(byte[] b,int f){return java.util.Base64.getEncoder().encodeToString(b);}}''',
'android/security/keystore/KeyProperties.java':'''package android.security.keystore;public class KeyProperties{public static final int PURPOSE_ENCRYPT=1,PURPOSE_DECRYPT=2;public static final String BLOCK_MODE_GCM="GCM",ENCRYPTION_PADDING_NONE="NoPadding";}''',
'android/security/keystore/KeyGenParameterSpec.java':'''package android.security.keystore;public class KeyGenParameterSpec implements java.security.spec.AlgorithmParameterSpec{public static class Builder{public Builder(String a,int b){}public Builder setBlockModes(String s){return this;}public Builder setEncryptionPaddings(String s){return this;}public KeyGenParameterSpec build(){return new KeyGenParameterSpec();}}}''',
'xyz/kretiv/studio/TestAccountRecovery.java':r'''package xyz.kretiv.studio;
import org.json.*;import java.util.concurrent.*;import java.io.*;import android.content.Context;
public class TestAccountRecovery{
 static final String TOKEN="klogin_"+"a".repeat(64),OTHER="klogin_"+"b".repeat(64);static final ConcurrentHashMap<String,String> values=new ConcurrentHashMap<>();
 static class Device extends AccountSession{
  int calls=0;String behavior="ok";CountDownLatch entered,finish;
  Device(){super(new Context());}JSONObject load(String n){return new JSONObject(values.getOrDefault(n,"{}"));}void save(String n,JSONObject x){values.put(n,x.toString());}void remove(String n){values.remove(n);}
  JSONObject post(String action,JSONObject data,String token)throws Exception{calls++;if(entered!=null){entered.countDown();finish.await();}if(behavior.equals("offline"))throw new IOException("offline");if(behavior.equals("unavailable"))throw new Exception("503");if(behavior.equals("revoked"))throw new SecurityException("401");if(action.equals("logout"))return new JSONObject().put("ok",true);return new JSONObject().put("ok",true).put("email",behavior.equals("wrong")?"vishal@kretiv.xyz":"sahil@kretiv.xyz").put("personId",behavior.equals("wrong")?"vishal":"sahil").put("expires",System.currentTimeMillis()+31536000000L);}
 }
 static void check(boolean value,String message){if(!value)throw new AssertionError(message);}
 static JSONObject session(long expires,String token){return new JSONObject().put("token",token).put("email","sahil@kretiv.xyz").put("personId","sahil").put("expires",expires);}
 public static void main(String[] args)throws Exception{
  values.clear();Device first=new Device();first.save("session",session(System.currentTimeMillis()-1000,TOKEN));check(!first.valid(),"Expired local cache unlocked offline");JSONObject renewed=new JSONObject(first.execute("refresh","{}"));check(renewed.getBoolean("configured"),"Live saved session did not recover");check(first.calls==1,"Recovery skipped server verification");check(!renewed.toString().contains(TOKEN),"Credential exposed to UI");check(new Device().valid(),"Session did not survive a fresh instance");
  for(String failure:new String[]{"offline","unavailable","wrong"}){Device d=new Device();d.behavior=failure;String before=values.get("session");JSONObject r=new JSONObject(d.execute("refresh","{}"));check(r.getBoolean("configured")&&r.getBoolean("retryable"),"Transient response forced a sign-in");check(before.equals(values.get("session")),"Transient response changed saved login");}
  first.save("session",session(System.currentTimeMillis()-1000,TOKEN));Device offline=new Device();offline.behavior="offline";JSONObject blocked=new JSONObject(offline.execute("refresh","{}"));check(!blocked.getBoolean("configured")&&blocked.getBoolean("savedSession"),"Expired offline session unlocked or lost retry");check(values.containsKey("session"),"Expired login discarded before online check");
  Device revoked=new Device();revoked.behavior="revoked";check(!new JSONObject(revoked.execute("refresh","{}")).getBoolean("configured"),"Revoked session unlocked");check(!values.containsKey("session"),"Revoked token retained");
  first.save("session",session(System.currentTimeMillis()+3600000,TOKEN));Device waiting=new Device();waiting.entered=new CountDownLatch(1);waiting.finish=new CountDownLatch(1);Thread worker=new Thread(()->waiting.execute("refresh","{}"));worker.start();waiting.entered.await();new Device().execute("logout","{}");waiting.finish.countDown();worker.join();check(!values.containsKey("session"),"In-flight refresh resurrected signed-out login");
  first.save("session",session(System.currentTimeMillis()+3600000,TOKEN));Device slow=new Device();slow.entered=new CountDownLatch(1);slow.finish=new CountDownLatch(1);Thread second=new Thread(()->slow.execute("refresh","{}"));second.start();slow.entered.await();first.save("session",session(System.currentTimeMillis()+3600000,OTHER));slow.finish.countDown();second.join();check(new Device().credential().equals(OTHER),"Old renewal replaced a newer login");
  System.out.println("PASS: actual Android account logic recovers stale expiry online, survives restart, retains login on outages, rejects revoked/expired offline sessions and cannot undo logout or a newer login. Device Keystore hardware is not simulated.");
 }
}'''}
for name,text in stubs.items():
 p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text,encoding='utf8')
classes=root/'classes';classes.mkdir(exist_ok=True);jdk=next((work/'android-tools/jdk').glob('*/bin/java.exe')).parent;jar=work/'android-tools/json-test.jar'
subprocess.run([str(jdk/'javac.exe'),'-encoding','UTF-8','-cp',str(jar),'-d',str(classes),*map(str,root.rglob('*.java')),str(work/'android-updatable/src/xyz/kretiv/studio/AccountSession.java')],check=True)
subprocess.run([str(jdk/'java.exe'),'-cp',str(classes)+';'+str(jar),'xyz.kretiv.studio.TestAccountRecovery'],check=True)
