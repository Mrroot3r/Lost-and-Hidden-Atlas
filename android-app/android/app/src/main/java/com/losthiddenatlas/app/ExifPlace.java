package com.losthiddenatlas.app;

import java.util.Locale;

/**
 * Where a photo says it was taken, from the four words of its EXIF block: latitude and longitude as degrees, minutes and
 * seconds written as fractions ("42/1,51/1,11880/1000"), and the half of the world each is in ("N", "W").
 *
 * For "Make a place from a photo" (the owner, December 5, 2026: a photo taken with no field log running had no way to
 * become a place). The plugin reads the words with Android's ExifInterface; this turns them into decimal degrees and refuses
 * what is not a place: nothing there, zero and zero (a camera with no fix), a zero denominator, a value out of range.
 * Plain Java, so it can be checked at a desk: tools/exif_check.sh.
 */
final class ExifPlace {

    private ExifPlace() {}

    /** {latitude, longitude} in decimal degrees, or null when the block gives no usable place. */
    static double[] read(String lat, String latRef, String lon, String lonRef) {
        double a = dms(lat), b = dms(lon);
        if (Double.isNaN(a) || Double.isNaN(b)) return null;
        if (a == 0 && b == 0) return null;
        if (a > 90 || b > 180) return null;
        if (latRef != null && latRef.trim().toUpperCase(Locale.US).startsWith("S")) a = -a;
        if (lonRef != null && lonRef.trim().toUpperCase(Locale.US).startsWith("W")) b = -b;
        return new double[] { a, b };
    }

    /** "42/1,51/1,11880/1000" as degrees; NaN when it cannot be read. One, two or three parts: each is a sixtieth of the one before. */
    private static double dms(String s) {
        if (s == null) return Double.NaN;
        String[] p = s.trim().split(",");
        if (p.length > 3 || p[0].trim().isEmpty()) return Double.NaN;
        double v = 0, div = 1;
        for (String part : p) {
            double x = frac(part);
            if (Double.isNaN(x) || x < 0) return Double.NaN;
            v += x / div;
            div *= 60;
        }
        return v;
    }

    private static double frac(String s) {
        try {
            String[] q = s.trim().split("/");
            double n = Double.parseDouble(q[0].trim());
            if (q.length == 1) return n;
            double d = Double.parseDouble(q[1].trim());
            return d == 0 ? Double.NaN : n / d;
        } catch (Exception e) {
            return Double.NaN;
        }
    }
}
