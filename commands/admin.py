"""Staff-facing admin commands for project bootstrap flows."""

from evennia.commands.default.muxcommand import MuxCommand

from infrastructure.importers import format_summary, import_starter_world
from systems.realms import place_character_in_starter_room, resolve_starter_room_id


class CmdImportStarterWorld(MuxCommand):
    """
    匯入或驗證 Phase 01 starter world 資料。

    用法:
      @importstarterworld
      @importstarterworld/dryrun
      @importstarterworld/apply

    第一版會載入並驗證 `data/` 底下的 starter JSON。
    使用 `/apply` 時，會把 starter rooms / exits / anchors upsert 到 Evennia。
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


class CmdStartSlice(MuxCommand):
    """
    將目前角色移到 Phase 01 starter slice。

    用法:
      @startslice
      @startslice frontier_town
      @startslice jinyong
      @startslice jianghu_forest_path
    """

    key = "@startslice"
    aliases = ("@starterroom", "@起始區")
    locks = "cmd:perm(Admin) or perm(Developer)"
    help_category = "Admin"
    account_caller = True

    def _get_active_character(self):
        caller = self.caller
        if hasattr(caller, "location"):
            return caller
        if hasattr(caller, "get_puppet"):
            return caller.get_puppet(self.session)
        return None

    def func(self):
        character = self._get_active_character()
        if not character:
            self.caller.msg("你目前沒有正在操作的角色。")
            return

        room_id = resolve_starter_room_id(self.args)
        room = place_character_in_starter_room(character, room_id)
        if not room:
            self.caller.msg(
                f"找不到 starter room `{room_id}`。請先執行 `@importstarterworld/apply`。"
            )
            return

        self.caller.msg(f"已將 {character.key} 移到 {room.key}。")
        character.execute_cmd("look")
