package com.losthiddenatlas.app;

import java.util.Locale;

/**
 * One line of a recording's fix log: every position fix the recorder received, kept or not, as text.
 *
 *   seconds,lat,lon,accuracy,speed,source,what[,keptLat,keptLon]
 *
 * lat and lon are the fix as the phone gave it, before smoothing. accuracy is the metres the phone claimed and speed its
 * metres a second, each -1 when it gave none. source is g (GPS), f (Android's blended position), n (network), p (passive)
 * or o. what is k (kept: then the smoothed place that was saved follows), s (not a step: too close to the last saved point),
 * a (accuracy too poor) or f (held back by the smoothing filter).
 *
 * The owner asked for it on December 5, 2026: a walk had drifted into a lake for a minute and a half while the phone
 * claimed 4 m, and the saved track alone could not say whether the fixes or the app were at fault. The page reads these
 * lines for the debug report (fixSum() in app.js). Plain Java, so it can be checked at a desk: tools/fix_check.sh.
 */
final class FixLine {

    private FixLine() {}

    static final char KEPT = 'k', TOO_CLOSE = 's', POOR = 'a', HELD = 'f';

    static char src(String provider) {
        if (provider == null) return 'o';
        switch (provider) {
            case "gps": return 'g';
            case "fused": return 'f';
            case "network": return 'n';
            case "passive": return 'p';
            default: return 'o';
        }
    }

    static String line(long seconds, double lat, double lon, float accuracy, float speed, String provider, char what, double keptLat, double keptLon) {
        String s = String.format(Locale.US, "%d,%.6f,%.6f,%s,%s,%c,%c", seconds, lat, lon, num(accuracy), num(speed), src(provider), what);
        if (what == KEPT) s += String.format(Locale.US, ",%.5f,%.5f", keptLat, keptLon);
        return s;
    }

    private static String num(float v) {
        return Float.isNaN(v) || v < 0 ? "-1" : String.format(Locale.US, "%.1f", v);
    }
}
