; Inno Setup script. Run build.ps1, which compiles the game first.
#ifndef AppVersion
  #define AppVersion "1.0.0"
#endif

[Setup]
AppId={{52947930-0486-5A57-B1A4-511E2C6F55F3}
AppName=LED Checkers
AppVersion={#AppVersion}
AppVerName=LED Checkers {#AppVersion}
DefaultDirName={autopf}\LED Checkers
DefaultGroupName=LED Checkers
DisableProgramGroupPage=yes
; Installs for the current user, so no administrator password is needed.
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
MinVersion=10.0
OutputDir=dist
OutputBaseFilename=LEDCheckersSetup-{#AppVersion}
UninstallDisplayIcon={app}\LEDCheckers.exe
SetupIconFile=assets\icon.ico
Compression=lzma2
SolidCompression=yes
WizardStyle=modern

[Tasks]
Name: "desktopicon"; Description: "Put a shortcut on the &desktop"

[InstallDelete]
; Clear the old version's libraries when upgrading.
Type: filesandordirs; Name: "{app}\_internal"

[Files]
Source: "dist\LEDCheckers\*"; DestDir: "{app}"; Flags: recursesubdirs ignoreversion

[Icons]
Name: "{autoprograms}\LED Checkers"; Filename: "{app}\LEDCheckers.exe"
Name: "{autodesktop}\LED Checkers"; Filename: "{app}\LEDCheckers.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\LEDCheckers.exe"; Description: "&Play LED Checkers now"; Flags: nowait postinstall skipifsilent
Filename: "{app}\LEDCheckers.exe"; Flags: nowait; Check: Reopen

[Code]
{ When the program itself starts this installer to update, it gives its
  number. Wait until it has closed, then open the new version. }
function OpenProcess(Access: Cardinal; Inherit: Boolean;
  Process: Cardinal): THandle; external 'OpenProcess@kernel32.dll stdcall';
function WaitForSingleObject(Handle: THandle;
  Milliseconds: Cardinal): Cardinal;
  external 'WaitForSingleObject@kernel32.dll stdcall';
function CloseHandle(Handle: THandle): Boolean;
  external 'CloseHandle@kernel32.dll stdcall';

function InitializeSetup: Boolean;
var
  Process: THandle;
begin
  Process := OpenProcess($100000, False,
    StrToIntDef(ExpandConstant('{param:WAITFOR|0}'), 0));
  if Process <> 0 then
  begin
    WaitForSingleObject(Process, 30000);
    CloseHandle(Process);
  end;
  Result := True;
end;

function Reopen: Boolean;
begin
  Result := WizardSilent and (ExpandConstant('{param:REOPEN|0}') = '1');
end;
