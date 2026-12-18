# "Write a board for me": setup (optional member feature)

Nothing here is live until you do these steps. The page already has the button; until the function exists it just says "did not work this time". Try it on a test Supabase project first.

## 1. An Anthropic API key with a spend limit
1. console.anthropic.com > create an account > Billing: add a small credit (for example £10) and **turn off auto-reload**.
2. Settings > Limits: set a monthly spend limit (for example £10).
3. API keys > Create key, named `makeyourown-boards`. Copy it once; you cannot see it again.

Cost: on `claude-haiku-5-5` one board is a fraction of a penny, so 300 a month for one supporter is still pennies. The site-wide daily cap (500) and your spend limit are the two safety stops.

## 2. The limits table
Supabase > SQL editor > paste all of `supabase/ai_boards.sql` > Run (after `schema.sql` and `uploads.sql`; safe to re-run).
Then Table editor > `ai_limits` to change any number without code: `enabled` (set 0 to switch the feature off for everyone), `free_per_month` 0 (the Add text button is locked for free accounts, so keep this at 0), `supporter_per_month` 300, `per_minute` 3, `site_per_day` 500.
`ai_usage` shows every write; sort by `created_at` to watch usage.

## 3. Deploy the function
With the Supabase CLI (`npm i -g supabase`, then `supabase login`):
```
supabase link --project-ref yjhbxieajolftawomvac
supabase secrets set ANTHROPIC_API_KEY=sk-ant-...
supabase functions deploy write-board
```
Leave "Verify JWT" on (the default); the function also checks the sign-in itself. Optional secret `AI_BOARD_MODEL` to pick another model.

## 4. Try it
Sign in on the site, open a room with a few paintings, add a text box, press **✨ Add text** (needs a supporter account). Check `ai_usage` gets a row. Press it 4 times in a minute to see the per-minute message. Set `enabled` to 0 to see the "switched off" message.

## Making someone a supporter
Until payments are connected, set it by hand: Table editor > `profiles` > change `plan` to `supporter`.

## Public wording
`app/membership.html` is the public page (linked from the top bar as Membership). Check the numbers match `ai_limits` if you change them. The wording is a draft that needs a lawyer; the privacy notice should also name Anthropic as a processor for this feature.
