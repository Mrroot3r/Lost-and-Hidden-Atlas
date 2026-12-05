package com.losthiddenatlas.app;

import android.content.Intent;
import android.net.Uri;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import androidx.activity.OnBackPressedCallback;
import com.getcapacitor.BridgeActivity;
import org.json.JSONObject;

public class MainActivity extends BridgeActivity {

    @Override
    public void onCreate(Bundle savedInstanceState) {
        registerPlugin(FieldLogPlugin.class);
        super.onCreate(savedInstanceState);

        // The page is never magnified, only the map (GUIDE.md section 9): once the whole screen came up a quarter bigger with
        // its edges cut off and there was no way back. The page refuses zoom too; this is the same rule on the WebView's side.
        try {
            android.webkit.WebSettings ws = bridge.getWebView().getSettings();
            ws.setSupportZoom(false);
            ws.setBuiltInZoomControls(false);
            ws.setDisplayZoomControls(false);
        } catch (Exception e) {}

        // Back closes whatever is open in the page (a sheet, a place, a popup). When nothing is open the app goes to the
        // background instead of closing, so the map and a running field log are still there when it is reopened.
        getOnBackPressedDispatcher().addCallback(
            this,
            new OnBackPressedCallback(true) {
                @Override
                public void handleOnBackPressed() {
                    try {
                        bridge
                            .getWebView()
                            .evaluateJavascript(
                                "(window.atlasBack&&window.atlasBack())?1:0",
                                value -> {
                                    if (!"1".equals(value)) moveTaskToBack(true);
                                }
                            );
                    } catch (Exception e) {
                        moveTaskToBack(true);
                    }
                }
            }
        );

        openLink(getIntent());
    }

    // A link to a place on the Atlas, opened in the app (the VIEW filter in the manifest). What follows the # of the link is the
    // place's id: it is handed to the page (window.atlasOpen), which opens the place. On a cold start the page and its places are
    // not there yet, so the hand-over is tried again every half second for up to twenty seconds.
    private void openLink(Intent intent) {
        try {
            if (intent == null || !Intent.ACTION_VIEW.equals(intent.getAction())) return;
            Uri u = intent.getData();
            if (u == null) return;
            String id = u.getFragment();
            if (id == null || id.isEmpty()) return;
            final String js = "(window.atlasOpen&&window.atlasOpen(" + JSONObject.quote(id) + "))?1:0";
            final Handler h = new Handler(Looper.getMainLooper());
            final int[] tries = { 0 };
            h.post(
                new Runnable() {
                    @Override
                    public void run() {
                        final Runnable self = this;
                        try {
                            bridge
                                .getWebView()
                                .evaluateJavascript(
                                    js,
                                    value -> {
                                        if (!"1".equals(value) && ++tries[0] < 40) h.postDelayed(self, 500);
                                    }
                                );
                        } catch (Exception e) {}
                    }
                }
            );
        } catch (Exception e) {}
    }

    // the app was already open when the link was tapped
    @Override
    protected void onNewIntent(Intent intent) {
        super.onNewIntent(intent);
        setIntent(intent);
        openLink(intent);
    }
}
