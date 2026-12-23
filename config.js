/* Public website settings. The publishable key only allows reading the weather and crowd tables
   (row level security blocks every write), so it is safe to have in a public repo. */
window.EA_CONFIG = {
  supabaseUrl: "https://ixbyvrwrjdxsdxjjrhzj.supabase.co",
  supabaseKey: "sb_publishable_z6tdM0Jq6a5yQ_n6Bnj02Q_tyZCLZoy",
  weatherSource: "National Weather Service",
  pollMinutes: 5
};
