/* Accounts are off while either value is empty (Supabase > Project settings > API keys).
   The publishable key is meant to be public; row-level security in supabase/schema.sql is what protects the data. */
window.GM_ACCOUNT = { url: "https://yjhbxieajolftawomvac.supabase.co", anonKey: "sb_publishable_q43r4SAbpMaq2amViAQQvA_RvYeniO2" };

/* Membership (Stripe). Everything stays off, and the site behaves as before, until "on" is true.
   Before switching on: run supabase/membership.sql, deploy the three Stripe functions and set their secrets (docs/membership-setup.md). */
window.GM_MEMBERSHIP = { on: false };
