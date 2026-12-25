package com.aurora.iconpack;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.DialogInterface;
import android.content.Intent;
import android.content.SharedPreferences;
import android.content.pm.PackageManager;
import android.content.pm.ResolveInfo;
import android.graphics.Color;
import android.graphics.Typeface;
import android.graphics.drawable.ColorDrawable;
import android.os.Bundle;
import android.text.Editable;
import android.text.TextUtils;
import android.text.TextWatcher;
import android.util.TypedValue;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.widget.AdapterView;
import android.widget.BaseAdapter;
import android.widget.EditText;
import android.widget.GridView;
import android.widget.ImageView;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;

import java.util.ArrayList;
import java.util.Collections;
import java.util.Comparator;
import java.util.List;
import java.util.Locale;

/** The one screen of the app: apply hints, app icon switcher, icon browser. */
public class MainActivity extends Activity {

    private SharedPreferences prefs;
    private final List<IconRegistry.Item> allIcons = new ArrayList<IconRegistry.Item>();
    private final List<IconRegistry.Item> shownIcons = new ArrayList<IconRegistry.Item>();
    private IconAdapter adapter;
    private TextView emptyHint;
    private TextView statsView;
    private EditText search;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        prefs = getSharedPreferences("aurora", MODE_PRIVATE);
        buildUi();
        allIcons.addAll(IconRegistry.all(this));
        filter("");
    }

    private int dp(int v) {
        return (int) TypedValue.applyDimension(TypedValue.COMPLEX_UNIT_DIP, v, getResources().getDisplayMetrics());
    }

    private TextView tv(String text, int sp, int color, boolean bold) {
        TextView t = new TextView(this);
        t.setText(text);
        t.setTextSize(sp);
        t.setTextColor(color);
        if (bold) t.setTypeface(Typeface.DEFAULT_BOLD);
        return t;
    }

    private LinearLayout card(int topMargin) {
        LinearLayout l = new LinearLayout(this);
        l.setOrientation(LinearLayout.VERTICAL);
        l.setBackgroundResource(R.drawable.bg_card);
        int p = dp(16);
        l.setPadding(p, p, p, p);
        LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        lp.topMargin = dp(topMargin);
        l.setLayoutParams(lp);
        return l;
    }

    private void buildUi() {
        ScrollView root = new ScrollView(this);
        root.setBackgroundColor(getColor(R.color.bg));
        LinearLayout col = new LinearLayout(this);
        col.setOrientation(LinearLayout.VERTICAL);
        int p = dp(16);
        col.setPadding(p, dp(24), p, dp(32));
        root.addView(col);

        // Hero
        LinearLayout hero = new LinearLayout(this);
        hero.setOrientation(LinearLayout.VERTICAL);
        hero.setBackgroundResource(R.drawable.bg_hero);
        int hp = dp(18);
        hero.setPadding(hp, hp, hp, hp);
        LinearLayout titleRow = new LinearLayout(this);
        titleRow.setOrientation(LinearLayout.HORIZONTAL);
        titleRow.setGravity(Gravity.CENTER_VERTICAL);
        ImageView mark = new ImageView(this);
        mark.setImageResource(R.drawable.ic_aurora_mark);
        titleRow.addView(mark, new LinearLayout.LayoutParams(dp(26), dp(26)));
        titleRow.addView(tv("  Aurora Icon Pack", 22, Color.WHITE, true));
        hero.addView(titleRow);
        TextView sub = tv("Dark glass icons with a colour glow.\nFree. Open source. No paywall.", 14, getColor(R.color.text_dim), false);
        sub.setPadding(0, dp(8), 0, 0);
        hero.addView(sub);
        statsView = tv("", 13, getColor(R.color.accent), true);
        statsView.setPadding(0, dp(8), 0, 0);
        hero.addView(statsView);
        col.addView(hero);

        // Apply card
        LinearLayout apply = card(14);
        apply.addView(tv("Apply the pack", 16, getColor(R.color.text), true));
        TextView applyHint = tv("Nova, Smart Launcher, Niagara and Lawnchair read this pack directly. Open the launcher's settings, choose Icon Pack and pick Aurora.", 13, getColor(R.color.text_dim), false);
        applyHint.setPadding(0, dp(6), 0, dp(4));
        apply.addView(applyHint);
        TextView applyHint2 = tv("Samsung, Nothing, OnePlus, OPPO or Realme: open the phone's theme settings and choose Aurora there. On Pixel, Xiaomi, Vivo or Honor, use a launcher like Nova or Smart Launcher.", 13, getColor(R.color.text_dim), false);
        applyHint2.setPadding(0, dp(4), 0, dp(12));
        apply.addView(applyHint2);
        TextView openSettings = tv("Open home / launcher settings", 14, getColor(R.color.accent), true);
        openSettings.setPadding(0, 0, 0, dp(4));
        openSettings.setOnClickListener(new View.OnClickListener() {
            public void onClick(View v) { openHomeSettings(); }
        });
        apply.addView(openSettings);
        col.addView(apply);

        // App icon switcher
        LinearLayout iconCard = card(12);
        iconCard.addView(tv("App icon of Aurora itself", 15, getColor(R.color.text), true));
        TextView iconHint = tv("Changes the icon of this app on your home screen. It hides and shows again for a moment, sometimes the launcher needs a refresh.", 13, getColor(R.color.text_dim), false);
        iconHint.setPadding(0, dp(6), 0, dp(12));
        iconCard.addView(iconHint);
        final String[] aliases = {null, "com.aurora.iconpack.LauncherDark", "com.aurora.iconpack.LauncherLight",
                "com.aurora.iconpack.LauncherViolet", "com.aurora.iconpack.LauncherSunset"};
        String[] labels = {"Default", "Dark", "Light", "Violet", "Sunset"};
        String current = prefs.getString("variant", "");
        LinearLayout variantRow = new LinearLayout(this);
        variantRow.setOrientation(LinearLayout.HORIZONTAL);
        for (int i = 0; i < aliases.length; i++) {
            final String alias = aliases[i];
            boolean active = alias == null ? current.isEmpty() : alias.equals(current);
            TextView chip = tv(labels[i], 13, active ? Color.WHITE : getColor(R.color.text_dim), true);
            chip.setGravity(Gravity.CENTER);
            chip.setBackgroundResource(active ? R.drawable.bg_chip_on : R.drawable.bg_chip);
            chip.setPadding(dp(6), dp(8), dp(6), dp(8));
            LinearLayout.LayoutParams lp = new LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1);
            lp.rightMargin = dp(6);
            chip.setLayoutParams(lp);
            chip.setOnClickListener(new View.OnClickListener() {
                public void onClick(View v) {
                    LauncherSupport.setIconVariant(MainActivity.this, alias);
                    prefs.edit().putString("variant", alias == null ? "" : alias).apply();
                    Toast.makeText(MainActivity.this, "Icon changed. It shows up after a moment.", Toast.LENGTH_SHORT).show();
                    LauncherSupport.openHomeSettings(MainActivity.this, true);
                }
            });
            variantRow.addView(chip);
        }
        iconCard.addView(variantRow);
        col.addView(iconCard);

        // Search
        search = new EditText(this);
        search.setHint("Search the icon set");
        search.setHintTextColor(getColor(R.color.text_dim));
        search.setTextColor(getColor(R.color.text));
        search.setSingleLine(true);
        search.setBackgroundResource(R.drawable.bg_search);
        search.setPadding(dp(16), dp(12), dp(16), dp(12));
        search.setTextSize(15);
        search.addTextChangedListener(new TextWatcher() {
            public void beforeTextChanged(CharSequence s, int start, int count, int after) { }
            public void onTextChanged(CharSequence s, int start, int before, int count) { filter(s.toString()); }
            public void afterTextChanged(Editable s) { }
        });
        LinearLayout.LayoutParams searchLp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        searchLp.topMargin = dp(20);
        col.addView(search, searchLp);

        emptyHint = tv("", 13, getColor(R.color.text_dim), false);
        emptyHint.setPadding(0, dp(10), 0, dp(6));
        col.addView(emptyHint);

        GridView grid = new GridView(this);
        grid.setNumColumns(4);
        grid.setVerticalSpacing(dp(12));
        grid.setHorizontalSpacing(dp(4));
        grid.setSelector(new ColorDrawable(Color.TRANSPARENT));
        grid.setStretchMode(GridView.STRETCH_COLUMN_WIDTH);
        adapter = new IconAdapter();
        grid.setAdapter(adapter);
        grid.setOnItemClickListener(new AdapterView.OnItemClickListener() {
            public void onItemClick(AdapterView<?> parent, View view, int position, long id) {
                if (position < shownIcons.size()) showIconPreview(shownIcons.get(position));
            }
        });
        col.addView(grid, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));

        TextView footer = tv("Aurora Icon Pack · open source · simple glass tiles in our own style.", 12, getColor(R.color.text_dim), false);
        footer.setPadding(0, dp(16), 0, 0);
        col.addView(footer);

        setContentView(root);
        updateStats();
    }

    private void updateStats() {
        statsView.setText(allIcons.size() + " icons  ·  free  ·  no account  ·  no ads");
    }

    private void filter(String query) {
        String q = query == null ? "" : query.toLowerCase(Locale.ROOT).trim();
        shownIcons.clear();
        for (IconRegistry.Item it : allIcons) {
            if (q.isEmpty() || it.key.toLowerCase(Locale.ROOT).contains(q)) shownIcons.add(it);
        }
        if (adapter != null) adapter.notifyDataSetChanged();
        if (emptyHint != null) {
            emptyHint.setText(shownIcons.isEmpty() ? "No icon matches. Try another word."
                    : "Tap any icon to see it big. These tiles are our own drawing, not copies of other apps.");
        }
    }

    private void showIconPreview(IconRegistry.Item it) {
        LinearLayout col = new LinearLayout(this);
        col.setOrientation(LinearLayout.VERTICAL);
        col.setGravity(Gravity.CENTER_HORIZONTAL);
        col.setBackgroundColor(getColor(R.color.surface));
        col.setPadding(dp(24), dp(24), dp(24), dp(8));
        ImageView iv = new ImageView(this);
        iv.setImageResource(it.resId);
        col.addView(iv, new LinearLayout.LayoutParams(dp(160), dp(160)));
        TextView name = tv(it.title(), 18, getColor(R.color.text), true);
        name.setPadding(0, dp(14), 0, 0);
        col.addView(name);
        TextView key = tv("Key: " + it.key, 12, getColor(R.color.text_dim), false);
        col.addView(key);
        new AlertDialog.Builder(this).setView(col).setPositiveButton("Close", null).show();
    }

    private void openHomeSettings() {
        try {
            startActivity(new Intent(android.provider.Settings.ACTION_HOME_SETTINGS));
        } catch (Exception e) {
            try { startActivity(new Intent(android.provider.Settings.ACTION_SETTINGS)); } catch (Exception ignored) { }
        }
    }

    private class IconAdapter extends BaseAdapter {
        public int getCount() { return shownIcons.size(); }
        public Object getItem(int position) { return shownIcons.get(position); }
        public long getItemId(int position) { return position; }

        public View getView(int position, View convertView, ViewGroup parent) {
            LinearLayout cell = new LinearLayout(MainActivity.this);
            cell.setOrientation(LinearLayout.VERTICAL);
            cell.setGravity(Gravity.CENTER_HORIZONTAL);
            cell.setPadding(dp(4), dp(8), dp(4), dp(4));
            IconRegistry.Item it = shownIcons.get(position);
            ImageView iv = new ImageView(MainActivity.this);
            iv.setImageResource(it.resId);
            int size = dp(60);
            cell.addView(iv, new LinearLayout.LayoutParams(size, size));
            TextView t = new TextView(MainActivity.this);
            t.setText(it.key.replace('_', ' '));
            t.setTextSize(11);
            t.setTextColor(getColor(R.color.text_dim));
            t.setGravity(Gravity.CENTER);
            t.setMaxLines(1);
            t.setEllipsize(TextUtils.TruncateAt.END);
            t.setPadding(dp(2), dp(6), dp(2), 0);
            cell.addView(t, new LinearLayout.LayoutParams(
                    ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));
            return cell;
        }
    }
}
