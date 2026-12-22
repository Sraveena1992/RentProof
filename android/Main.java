package com.sraveena.rentproof;
import android.app.Activity;
import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.print.PrintManager;
import android.webkit.*;
import android.widget.Toast;
import java.io.*;
import java.nio.charset.StandardCharsets;

public class Main extends Activity {
 private WebView web;
 private ValueCallback<Uri[]> choose;
 private String pending;
 private void message(String s){Toast.makeText(this,s,Toast.LENGTH_LONG).show();}
 @Override public void onCreate(Bundle state){
  super.onCreate(state);
  web=new WebView(this);
  web.setOnApplyWindowInsetsListener((view,i)->{
   view.setPadding(i.getSystemWindowInsetLeft(),i.getSystemWindowInsetTop(),i.getSystemWindowInsetRight(),i.getSystemWindowInsetBottom());return i;
  });
  setContentView(web);
  WebSettings settings=web.getSettings();
  settings.setAllowFileAccess(false);
  settings.setAllowContentAccess(false);
  settings.setBlockNetworkLoads(true);
  settings.setJavaScriptEnabled(true);
  web.setWebViewClient(new WebViewClient(){
   @Override public boolean shouldOverrideUrlLoading(WebView w,WebResourceRequest r){return true;}
  });
  web.setWebChromeClient(new WebChromeClient(){
   @Override public boolean onShowFileChooser(WebView view,ValueCallback<Uri[]> callback,FileChooserParams params){
    if(choose!=null)choose.onReceiveValue(null);
    choose=callback;
    boolean json=java.util.Arrays.toString(params.getAcceptTypes()).contains("json");
    Intent i=new Intent(Intent.ACTION_OPEN_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE).setType(json?"*/*":"image/*");
    startActivityForResult(i,1);return true;
   }
  });
  web.addJavascriptInterface(new Export(),"RentNative");
  try(InputStream in=getAssets().open("index.html")){
   ByteArrayOutputStream buf=new ByteArrayOutputStream();
   byte[] chunk=new byte[8192];int n;
   while((n=in.read(chunk))!=-1)buf.write(chunk,0,n);
   web.loadDataWithBaseURL("https://rentproof.invalid/",buf.toString("UTF-8"),"text/html","utf-8",null);
  }catch(IOException e){message("Application asset missing");}
 }
 public final class Export {
  @JavascriptInterface public void printReport(){
   runOnUiThread(()->((PrintManager)getSystemService(PRINT_SERVICE)).print("RentProof",web.createPrintDocumentAdapter("RentProof"),null));
  }
  @JavascriptInterface public void save(String name,String value){
   runOnUiThread(()->{
    if(pending!=null)return;
    pending=value;
    startActivityForResult(new Intent(Intent.ACTION_CREATE_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE)
     .setType(name.endsWith(".json")?"application/json":"text/plain").putExtra(Intent.EXTRA_TITLE,name),2);
   });
  }
 }
 @Override protected void onActivityResult(int code,int status,Intent data){
  super.onActivityResult(code,status,data);
  Uri uri=status==RESULT_OK&&data!=null?data.getData():null;
  if(uri!=null&&!"content".equals(uri.getScheme()))uri=null;
  if(code==1&&choose!=null){choose.onReceiveValue(uri==null?null:new Uri[]{uri});choose=null;}
  if(code==2){
   String value=pending;pending=null;
   if(uri!=null&&value!=null)try(OutputStream out=getContentResolver().openOutputStream(uri)){
    if(out==null)throw new IOException();
    out.write(value.getBytes(StandardCharsets.UTF_8));message("Saved");
   }catch(Exception e){message("Could not save file");}
  }
 }
}
