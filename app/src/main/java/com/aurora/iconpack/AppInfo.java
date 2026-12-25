package com.aurora.iconpack;

/** One installed app that has an Aurora icon. */
public final class AppInfo {
    public final String label;
    public final String packageName;
    public final int iconRes;
    public final int nativeIconRes;

    public AppInfo(String label, String packageName, int iconRes, int nativeIconRes) {
        this.label = label;
        this.packageName = packageName;
        this.iconRes = iconRes;
        this.nativeIconRes = nativeIconRes;
    }
}
