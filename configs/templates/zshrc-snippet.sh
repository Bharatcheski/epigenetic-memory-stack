# Add to ~/.zshrc on any Mac using Bharatcheski/tolaria-vault
export PATH="$HOME/.local/bin:/opt/homebrew/bin:$PATH"

# Vault + Tolaria (generated path — run bootstrap-machine.sh to refresh)
[[ -f "$HOME/Documents/Obsidian_AI_Memory/scripts/machine-env.sh" ]] && \
  source "$HOME/Documents/Obsidian_AI_Memory/scripts/machine-env.sh"

# Aliases (optional)
alias vault='cd "$HOME/Documents/Obsidian_AI_Memory"'
alias tolaria-vault='cd "$HOME/Documents/Obsidian_AI_Memory"'
alias buzz-status='buzz-manage status 2>/dev/null || buzz --help'
alias openclaw-live='openclaw gateway start && openclaw dashboard'
