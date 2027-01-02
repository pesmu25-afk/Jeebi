# يضيف ودجت ➕ وأيقونة الإشعار. يشتغل بعد: npx cap add android
import glob, re, os, shutil
main = glob.glob('android/app/src/main/java/**/MainActivity.java', recursive=True)[0]
pkg = re.search(r'package\s+([\w.]+)', open(main).read()).group(1)
res = 'android/app/src/main/res'
def put(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(text)
A = 'xmlns:android="http://schemas.android.com/apk/res/android"'
# أيقونة الإشعار الصغيرة: شعار جيبي (العملة والجيب) بلون أبيض، أندرويد ما يقبل ألوان هنا
put(res+'/drawable/ic_stat_jeebi.xml', f'<vector {A} android:width="24dp" android:height="24dp" android:viewportWidth="48" android:viewportHeight="48"><path android:fillColor="#FFFFFF" android:pathData="M24,2.5a6.5,6.5 0,1 1,-0.01 0z"/><path android:fillColor="#FFFFFF" android:fillType="evenOdd" android:pathData="M6,18h36v13c0,10 -8,15 -18,15s-18,-5 -18,-15z M12,24q12,9 24,0v4q-12,9 -24,0z"/></vector>')
shutil.copy('icon-192.png', res+'/drawable/jeebi_large.png')
put(res+'/drawable/widget_bg.xml', f'<shape {A} android:shape="oval"><solid android:color="#5B4BD6"/></shape>')
put(res+'/layout/widget_add.xml', f'<FrameLayout {A} android:layout_width="match_parent" android:layout_height="match_parent"><TextView android:id="@+id/add" android:layout_width="56dp" android:layout_height="56dp" android:layout_gravity="center" android:background="@drawable/widget_bg" android:gravity="center" android:text="+" android:textColor="#FFFFFF" android:textSize="34sp"/></FrameLayout>')
put(res+'/xml/widget_info.xml', f'<appwidget-provider {A} android:minWidth="56dp" android:minHeight="56dp" android:initialLayout="@layout/widget_add" android:resizeMode="none"/>')
put(os.path.join(os.path.dirname(main), 'AddWidget.java'), f'''package {pkg};
import android.app.PendingIntent;
import android.appwidget.AppWidgetManager;
import android.appwidget.AppWidgetProvider;
import android.content.Context;
import android.content.Intent;
import android.net.Uri;
import android.widget.RemoteViews;
public class AddWidget extends AppWidgetProvider {{
  @Override public void onUpdate(Context c, AppWidgetManager m, int[] ids) {{
    Intent i = new Intent(Intent.ACTION_VIEW, Uri.parse("jeebi://add"), c, MainActivity.class);
    PendingIntent p = PendingIntent.getActivity(c, 0, i, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
    RemoteViews v = new RemoteViews(c.getPackageName(), R.layout.widget_add);
    v.setOnClickPendingIntent(R.id.add, p);
    for (int id : ids) m.updateAppWidget(id, v);
  }}
}}
''')
mf = 'android/app/src/main/AndroidManifest.xml'
s = open(mf, encoding='utf-8').read()
if 'AddWidget' not in s:
    s = s.replace('</application>', f'''<receiver android:name="{pkg}.AddWidget" android:exported="false" android:label="جيبي ➕">
  <intent-filter><action android:name="android.appwidget.action.APPWIDGET_UPDATE"/></intent-filter>
  <meta-data android:name="android.appwidget.provider" android:resource="@xml/widget_info"/>
</receiver>
</application>''')
    put(mf, s)
