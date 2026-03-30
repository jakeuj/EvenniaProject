"""Staff-facing admin commands for project bootstrap flows."""

from evennia.commands.default.muxcommand import MuxCommand

from infrastructure.importers import format_summary, import_starter_world


class CmdImportStarterWorld(MuxCommand):
    """
    匯入或驗證 Phase 01 starter world 資料。

    用法:
      @importstarterworld
      @importstarterworld/dryrun
      @importstarterworld/apply

    目前第一版會先載入並驗證 `data/` 底下的 starter JSON，
    回報摘要，並提示還缺哪些 room/exits payload 檔案。
    """

    key = "@importstarterworld"
    aliases = ("@importstarter",)
    locks = "cmd:perm(Admin) or perm(Developer)"
    help_category = "Admin"
    switch_options = ("dryrun", "apply")
    account_caller = True

    def func(self):
        dry_run = "apply" not in self.switches
        summary = import_starter_world(dry_run=dry_run)
        self.caller.msg(format_summary(summary))
