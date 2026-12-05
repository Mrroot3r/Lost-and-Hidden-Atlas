package com.losthiddenatlas.app;

import android.content.Context;
import java.io.BufferedReader;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.IOException;
import java.io.RandomAccessFile;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

/**
 * Track points on disk: one text file per field log, one "lat,lon,unixSeconds" line per point.
 * The recording service appends; the page reads. Nothing here depends on the page being alive.
 */
final class TrackStore {

    private TrackStore() {}

    static boolean validId(String id) {
        return id != null && id.matches("[A-Za-z0-9_-]{1,64}");
    }

    private static File file(Context c, String id) {
        File dir = new File(c.getFilesDir(), "tracks");
        if (!dir.exists()) dir.mkdirs();
        return new File(dir, id + ".csv");
    }

    static synchronized void append(Context c, String id, double lat, double lon, long seconds) {
        try (FileWriter w = new FileWriter(file(c, id), true)) {
            w.write(String.format(Locale.US, "%.5f,%.5f,%d\n", lat, lon, seconds));
        } catch (Exception ignored) {}
    }

    /** Every point from index "from" on, as {lat, lon, seconds}. */
    static synchronized List<double[]> read(Context c, String id, int from) {
        List<double[]> out = new ArrayList<>();
        File f = file(c, id);
        if (!f.exists()) return out;
        try (BufferedReader r = new BufferedReader(new FileReader(f))) {
            String line;
            int i = 0;
            while ((line = r.readLine()) != null) {
                if (i++ < from) continue;
                String[] p = line.split(",");
                if (p.length < 3) continue;
                try {
                    out.add(new double[] { Double.parseDouble(p[0]), Double.parseDouble(p[1]), Double.parseDouble(p[2]) });
                } catch (NumberFormatException ignored) {}
            }
        } catch (Exception ignored) {}
        return out;
    }

    static synchronized int count(Context c, String id) {
        File f = file(c, id);
        if (!f.exists()) return 0;
        int n = 0;
        try (BufferedReader r = new BufferedReader(new FileReader(f))) {
            while (r.readLine() != null) n++;
        } catch (Exception ignored) {}
        return n;
    }

    static synchronized void delete(Context c, String id) {
        File f = file(c, id);
        if (f.exists()) f.delete();
        File m = marks(c, id);
        if (m.exists()) m.delete();
        File x = fixes(c, id);
        if (x.exists()) x.delete();
    }

    // ---- the fix log: every position fix the recorder received for a log, one FixLine a line, for the debug report ----

    private static File fixes(Context c, String id) {
        return new File(file(c, id).getParentFile(), id + ".fixes.csv");
    }

    static synchronized void appendFix(Context c, String id, String line) {
        try (FileWriter w = new FileWriter(fixes(c, id), true)) {
            w.write(line);
            w.write('\n');
        } catch (Exception ignored) {}
    }

    /** The end of the fix log, at most maxBytes of it and from the start of a line; "" when there is none. */
    static synchronized String readFixes(Context c, String id, int maxBytes) {
        File f = fixes(c, id);
        if (!f.exists()) return "";
        try (RandomAccessFile r = new RandomAccessFile(f, "r")) {
            long len = r.length(), from = Math.max(0, len - maxBytes);
            r.seek(from);
            byte[] b = new byte[(int) (len - from)];
            r.readFully(b);
            String s = new String(b, StandardCharsets.UTF_8);
            if (from > 0) {
                int nl = s.indexOf('\n');
                s = nl < 0 ? "" : s.substring(nl + 1);
            }
            return s;
        } catch (Exception e) {
            return "";
        }
    }

    // ---- marks: pins dropped from the notification's "Mark here" button, one "lat,lon,seconds" line each ----

    private static File marks(Context c, String id) {
        return new File(file(c, id).getParentFile(), id + ".marks.csv");
    }

    /** lat and lon may be NaN when the phone had no position yet; the page then places the mark from the track. */
    static synchronized void appendMark(Context c, String id, double lat, double lon, long seconds) {
        try (FileWriter w = new FileWriter(marks(c, id), true)) {
            if (Double.isNaN(lat) || Double.isNaN(lon)) w.write(String.format(Locale.US, ",,%d\n", seconds));
            else w.write(String.format(Locale.US, "%.5f,%.5f,%d\n", lat, lon, seconds));
        } catch (Exception ignored) {}
    }

    static synchronized List<double[]> readMarks(Context c, String id, int from) {
        List<double[]> out = new ArrayList<>();
        File f = marks(c, id);
        if (!f.exists()) return out;
        try (BufferedReader r = new BufferedReader(new FileReader(f))) {
            String line;
            int i = 0;
            while ((line = r.readLine()) != null) {
                if (i++ < from) continue;
                String[] p = line.split(",", -1);
                if (p.length < 3) continue;
                try {
                    boolean none = p[0].isEmpty() || p[1].isEmpty();
                    out.add(new double[] { none ? Double.NaN : Double.parseDouble(p[0]), none ? Double.NaN : Double.parseDouble(p[1]), Double.parseDouble(p[2]) });
                } catch (NumberFormatException ignored) {}
            }
        } catch (Exception ignored) {}
        return out;
    }

    // ---- "Near me": the places and leads the recorder should buzz near, as the page last handed them over (see NearList) ----

    private static File near(Context c) {
        return new File(c.getFilesDir(), "near.txt");
    }

    /** Replaces the list in one step, so the recorder never reads half a file. */
    static synchronized void writeNear(Context c, String text) throws IOException {
        File tmp = new File(c.getFilesDir(), "near.txt.tmp");
        try (FileOutputStream o = new FileOutputStream(tmp)) {
            o.write(text.getBytes(StandardCharsets.UTF_8));
        }
        if (!tmp.renameTo(near(c))) throw new IOException("could not replace near.txt");
    }

    /** The saved list, or null when there is none. */
    static synchronized String readNear(Context c) {
        File f = near(c);
        if (!f.exists()) return null;
        try (FileInputStream in = new FileInputStream(f)) {
            byte[] b = new byte[(int) f.length()];
            int n = 0;
            while (n < b.length) {
                int r = in.read(b, n, b.length - n);
                if (r < 0) break;
                n += r;
            }
            return new String(b, 0, n, StandardCharsets.UTF_8);
        } catch (Exception e) {
            return null;
        }
    }

    /** Changes whenever the list is rewritten; 0 when there is no list. */
    static synchronized long nearStamp(Context c) {
        File f = near(c);
        return f.exists() ? f.lastModified() * 31L + f.length() : 0L;
    }
}
