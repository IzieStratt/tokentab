# fish completions for tokentab
complete -c tokentab -f
complete -c tokentab -n __fish_use_subcommand -a setup -d 'log in, preview, sync, turn on auto sync'
complete -c tokentab -n __fish_use_subcommand -a login -d 'sign in to tokenmaxxing.sh'
complete -c tokentab -n __fish_use_subcommand -a sync -d 'upload local usage'
complete -c tokentab -n __fish_use_subcommand -a status -d 'profile link, totals and rank'
complete -c tokentab -n __fish_use_subcommand -a claude -d 'Claude Code cost and cache hit rate'
complete -c tokentab -n __fish_use_subcommand -a bug -d 'report a bug on GitHub'
complete -c tokentab -s h -l help -d 'show help'
complete -c tokentab -n __fish_use_subcommand -l version -d 'show version'
complete -c tokentab -n '__fish_seen_subcommand_from sync' -l dry-run -d 'show totals, send nothing'
complete -c tokentab -n '__fish_seen_subcommand_from claude' -l days -x -a '1 7 30 90' -d 'only the last N days'
