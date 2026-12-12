using UnrealBuildTool;

public class HurricanePartyTarget : TargetRules
{
    public HurricanePartyTarget(TargetInfo target) : base(target)
    {
        Type = TargetType.Game;
        DefaultBuildSettings = BuildSettingsVersion.Latest;
        ExtraModuleNames.Add("HurricaneParty");
    }
}
