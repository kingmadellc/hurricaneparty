using UnrealBuildTool;

public class HurricanePartyEditorTarget : TargetRules
{
    public HurricanePartyEditorTarget(TargetInfo target) : base(target)
    {
        Type = TargetType.Editor;
        DefaultBuildSettings = BuildSettingsVersion.Latest;
        ExtraModuleNames.Add("HurricaneParty");
    }
}
