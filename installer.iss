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
