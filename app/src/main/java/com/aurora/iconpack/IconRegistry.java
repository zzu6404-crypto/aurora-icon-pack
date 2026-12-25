package com.aurora.iconpack;

import android.content.Context;
import android.content.res.Resources;

import org.json.JSONObject;

import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.util.ArrayList;
import java.util.Collections;
import java.util.Iterator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;

/** Loads assets/icon_map.json and maps app packages to our icons. */
public final class IconRegistry {

    public static final class Item {
        public final String key;
        public final String drawableName;
        public final int resId;

        Item(String key, String drawableName, int resId) {
            this.key = key;
            this.drawableName = drawableName;
            this.resId = resId;
        }

        /** Nice display name: "playstore" -> "Playstore". */
        public String title() {
            String s = key.replace('_', ' ').trim();
            if (s.isEmpty()) return s;
            return Character.toUpperCase(s.charAt(0)) + s.substring(1);
        }
    }

    private static Map<String, Item> byKey;
    private static List<Item> items;

    private IconRegistry() {
    }

    private static synchronized void ensure(Context c) {
        if (byKey != null) return;
        Map<String, Item> map = new LinkedHashMap<String, Item>();
        try {
            BufferedReader r = new BufferedReader(new InputStreamReader(c.getAssets().open("icon_map.json"), "UTF-8"));
            StringBuilder sb = new StringBuilder();
            String line;
            while ((line = r.readLine()) != null) sb.append(line);
            r.close();
            JSONObject root = new JSONObject(sb.toString());
            JSONObject phone = root.optJSONObject("phone");
            Resources res = c.getResources();
            String pkg = c.getPackageName();
            if (phone != null) {
                for (Iterator<String> it = phone.keys(); it.hasNext(); ) {
                    String key = it.next();
                    String name = phone.optString(key);
                    String drawable = name;
                    int slash = drawable.lastIndexOf('/');
                    if (slash >= 0) drawable = drawable.substring(slash + 1);
                    int id = res.getIdentifier(drawable, "drawable", pkg);
                    if (id != 0) map.put(key, new Item(key, drawable, id));
                }
            }
        } catch (Exception ignored) {
        }
        byKey = Collections.unmodifiableMap(map);
        items = new ArrayList<Item>(map.values());
    }

    public static List<Item> all(Context c) {
        ensure(c);
        return items;
    }

    public static Item find(Context c, String key) {
        ensure(c);
        return byKey.get(key);
    }

    /** Our icon for an installed app, or 0 if the pack has none. */
    public static int tryDrawableFor(Context c, String packageName, String label) {
        ensure(c);
        Item it = byKey.get(keyFor(packageName));
        if (it == null && label != null) it = byKey.get(keyForLabel(label));
        return it == null ? 0 : it.resId;
    }

    /** Fallback icon for missing apps. */
    public static int defaultDrawable(Context c) {
        ensure(c);
        Item it = byKey.get("__default__");
        return it == null ? 0 : it.resId;
    }

    /** com.example.app -> "example": last package segment, skipping common suffixes. */
    public static String keyFor(String packageName) {
        if (packageName == null) return "";
        String[] p = packageName.split("\\.");
        if (p.length == 0) return "";
        String last = p[p.length - 1].toLowerCase(Locale.ROOT);
        String[] suffixes = {"pro", "lite", "free", "beta", "android", "apk", "client", "mobile"};
        for (String s : suffixes) {
            if (last.equals(s) && p.length > 1) last = p[p.length - 2].toLowerCase(Locale.ROOT);
        }
        if (packageName.equals("com.android.chrome") || last.equals("chrome")) last = "chrome";
        if (last.equals("gm") || last.equals("gm2")) last = "gmail";
        if (last.equals("vending") || last.equals("phonesky")) last = "playstore";
        if (last.equals("dialer")) last = "phone";
        if (last.equals("messaging")) last = "chat";
        if (last.equals("documentsui")) last = "files";
        return last;
    }

    public static String keyForLabel(String label) {
        String s = label.toLowerCase(Locale.ROOT).trim();
        int sp = s.indexOf(' ');
        if (sp > 0) s = s.substring(0, sp);
        return s;
    }
}
