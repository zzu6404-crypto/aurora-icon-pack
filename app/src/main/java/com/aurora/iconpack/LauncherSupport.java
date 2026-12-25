package com.aurora.iconpack;

import android.content.ComponentName;
import android.content.Context;
import android.content.Intent;
import android.content.pm.PackageManager;

/** Turns the app's own icon into another colour variant. */
public final class LauncherSupport {

    private LauncherSupport() {
    }

    /**
     * Enables one launcher alias. Pass null for the normal app icon.
     * The app hides itself from the launcher for a moment: the new icon shows up afterwards.
     */
    public static void setIconVariant(Context c, String alias) {
        String[] variants = {"com.aurora.iconpack.LauncherDefault", "com.aurora.iconpack.LauncherDark",
                "com.aurora.iconpack.LauncherLight", "com.aurora.iconpack.LauncherViolet",
                "com.aurora.iconpack.LauncherSunset"};
        PackageManager pm = c.getPackageManager();
        String keep = alias == null ? "com.aurora.iconpack.LauncherDefault" : alias;
        for (String a : variants) {
            int state = a.equals(keep) ? PackageManager.COMPONENT_ENABLED_STATE_ENABLED
                    : PackageManager.COMPONENT_ENABLED_STATE_DISABLED;
            pm.setComponentEnabledSetting(new ComponentName(c, a), state, PackageManager.DONT_KILL_APP);
        }
        pm.setComponentEnabledSetting(new ComponentName(c, "com.aurora.iconpack.MainActivity"),
                PackageManager.COMPONENT_ENABLED_STATE_DISABLED, PackageManager.DONT_KILL_APP);
    }

    public static void openHomeSettings(Context c, boolean close) {
        try {
            Intent i = new Intent(android.provider.Settings.ACTION_HOME_SETTINGS);
            if (!(c instanceof android.app.Activity)) i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
            c.startActivity(i);
        } catch (Exception e) {
            try {
                Intent i = new Intent(android.provider.Settings.ACTION_SETTINGS);
                i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                c.startActivity(i);
            } catch (Exception ignored) { }
        }
    }
}
