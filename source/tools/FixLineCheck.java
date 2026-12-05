package com.losthiddenatlas.app;

/**
 * Desk check of the line the Android recorder writes for every position fix (FixLine.java). Run it with tools/fix_check.sh.
 * It cannot prove the phone writes the file; it proves each line says what tools/debug_test.js and the page expect to read.
 */
public class FixLineCheck {
    static int fails = 0;

    static void ok(String what, boolean cond, Object got) {
        System.out.println((cond ? "ok   " : "FAIL ") + what + (got == null ? "" : "  [" + got + "]"));
        if (!cond) fails++;
    }

    public static void main(String[] args) {
        String kept = FixLine.line(1796000000L, 40.0000004, -75.0, 3.94f, 1.23f, "fused", FixLine.KEPT, 40.000004, -75.000001);
        ok("a kept fix: time, the raw place to 6 places, accuracy, speed, where it came from, kept, and the place saved", kept.equals("1796000000,40.000000,-75.000000,3.9,1.2,f,k,40.00000,-75.00000"), kept);
        String close = FixLine.line(1796000002L, 40.00001, -75.0, 4.1f, 1.3f, "fused", FixLine.TOO_CLOSE, 0, 0);
        ok("a fix dropped as too close carries no saved place", close.equals("1796000002,40.000010,-75.000000,4.1,1.3,f,s"), close);
        String poor = FixLine.line(1796000006L, 40.00005, -75.0, 60f, -1f, "gps", FixLine.POOR, 0, 0);
        ok("a poor fix from GPS, with no speed", poor.equals("1796000006,40.000050,-75.000000,60.0,-1,g,a"), poor);
        String held = FixLine.line(1796000010L, 40.00041, -75.0, -1f, Float.NaN, null, FixLine.HELD, 0, 0);
        ok("no accuracy, no speed, no source: -1, -1 and o", held.equals("1796000010,40.000410,-75.000000,-1,-1,o,f"), held);
        ok("sources: network n, passive p, anything else o", FixLine.src("network") == 'n' && FixLine.src("passive") == 'p' && FixLine.src("mystery") == 'o', null);
        ok("a comma can never come from a number: the locale is fixed", kept.split(",").length == 9 && close.split(",").length == 7, null);
        System.out.println(fails == 0 ? "fix line check passed" : fails + " FAILED");
        if (fails != 0) System.exit(1);
    }
}
