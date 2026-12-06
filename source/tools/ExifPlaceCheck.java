package com.losthiddenatlas.app;

/**
 * Desk check of ExifPlace.java, which turns the place a photo's EXIF block gives (degrees, minutes and seconds as fractions,
 * and N/S, E/W) into decimal degrees. Run it with tools/exif_check.sh. It cannot prove the phone hands the app a photo's
 * EXIF block; it proves that what the phone hands over is read right, and that nonsense is refused.
 */
public class ExifPlaceCheck {
    static int fails = 0;

    static void ok(String what, boolean cond, Object got) {
        System.out.println((cond ? "ok   " : "FAIL ") + what + (got == null ? "" : "  [" + got + "]"));
        if (!cond) fails++;
    }

    static boolean near(double a, double b) { return Math.abs(a - b) < 1e-6; }

    public static void main(String[] args) {
        double[] p = ExifPlace.read("42/1,51/1,11880/1000", "N", "73/1,53/1,40560/1000", "W");
        ok("degrees, minutes and seconds as fractions, north and west", p != null && near(p[0], 42 + 51 / 60.0 + 11.88 / 3600) && near(p[1], -(73 + 53 / 60.0 + 40.56 / 3600)), p == null ? null : p[0] + "," + p[1]);
        p = ExifPlace.read("33/1,52/1,0/1", "S", "151/1,12/1,30/1", "E");
        ok("south is negative, east positive", p != null && near(p[0], -(33 + 52 / 60.0)) && near(p[1], 151 + 12.5 / 60.0), p == null ? null : p[0] + "," + p[1]);
        p = ExifPlace.read("42/1,5119800/100000,0/1", "N", "73/1,5367600/100000,0/1", "W");
        ok("minutes carrying the seconds as a fraction (some cameras write it so)", p != null && near(p[0], 42 + 51.198 / 60.0) && near(p[1], -(73 + 53.676 / 60.0)), p == null ? null : p[0] + "," + p[1]);
        ok("no place in the photo: null", ExifPlace.read(null, null, null, null) == null && ExifPlace.read("", "N", "", "W") == null, null);
        ok("zero, zero is a camera with no fix, not a place", ExifPlace.read("0/1,0/1,0/1", "N", "0/1,0/1,0/1", "E") == null, null);
        ok("a zero denominator is refused", ExifPlace.read("42/0,51/1,0/1", "N", "73/1,53/1,0/1", "W") == null, null);
        ok("out of range is refused", ExifPlace.read("95/1,0/1,0/1", "N", "73/1,0/1,0/1", "W") == null && ExifPlace.read("42/1,0/1,0/1", "N", "190/1,0/1,0/1", "W") == null, null);
        ok("words that are not numbers are refused", ExifPlace.read("north", "N", "west", "W") == null, null);
        p = ExifPlace.read("42/1,51/1,11880/1000", null, "73/1,53/1,40560/1000", null);
        ok("no N/S or E/W given: taken as north and east, as the standard says", p != null && p[0] > 0 && p[1] > 0, p == null ? null : p[0] + "," + p[1]);
        System.out.println(fails == 0 ? "exif place check passed" : fails + " FAILED");
        if (fails != 0) System.exit(1);
    }
}
