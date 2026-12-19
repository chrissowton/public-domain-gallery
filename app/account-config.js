/* Accounts are off while either value is empty (Supabase > Project settings > API keys).
   The publishable key is meant to be public; row-level security in supabase/schema.sql is what protects the data. */
window.GM_ACCOUNT = { url: "https://yjhbxieajolftawomvac.supabase.co", anonKey: "sb_publishable_q43r4SAbpMaq2amViAQQvA_RvYeniO2" };

/* Membership (Stripe). Everything stays off, and the site behaves as before, until "on" is true.
   Before switching on: run supabase/membership.sql, deploy the three Stripe functions and set their secrets (docs/membership-setup.md). */
window.GM_MEMBERSHIP = { on: true };

/* "Write for me" room boards: the button stays hidden until this is true.
   Before switching on: run supabase/ai_boards.sql, set ANTHROPIC_API_KEY and deploy write-board (docs/ai-boards-setup.md). */
window.GM_AI_BOARDS = { on: true };

/* Share pass (one-off £1.49 per gallery). Stays hidden until the database says it is on: set ai_limits.pass_enabled = 1 after the setup in docs/share-pass-setup.md. */
window.GM_SHAREPASS = { on: true };
