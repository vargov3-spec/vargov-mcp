global Vargov3D_Uninstall
global Vargov3D_UninstallCore
global Vargov3D_Native
(
  local dirs=#((getDir #userScripts)+"\\Vargov3D",getDir #userMacros,getDir #userStartupScripts,getDir #userIcons)
  local entries=#(
    #("p0000.ms",1,"assembly.ms","E4A2B2D4D8C2BBA6A8A69F3F33DEAA481B4001A4C0B9CFDD32F5BA72249BD148"),
    #("p0001.bin",1,"data/LC0612.bin","2BDA425635D757CF6C21F9CA57096B1B12C6CE86F10762A59DE447D2D5AA1C7A"),
    #("p0002.bin",1,"data/LC0622.bin","B7B0440CBDD35F63EAC039381C852586A97AF23B66A56ECA731F22B32A625ECF"),
    #("p0003.bin",1,"data/LC0624.bin","596F59D6EE16D6DD913C80235C2E4EE78B7E470E88B533A1757E3B1CD6E25720"),
    #("p0004.bin",1,"data/LC0625.bin","2F5B0602204C0DE83E9918FB8B1020EDC5D81759EC84E15C8ADECBBC45339864"),
    #("p0005.bin",1,"data/LC0626.bin","D5008AE9E93C2920206E9BA865191637613EDD75B16AF8381AAB9A94BBFC9AF6"),
    #("p0006.bin",1,"data/LC0627.bin","A47BFE3C29D3906C83520C49C983BA283C6764045C6506C5FBEE91F0C1894E29"),
    #("p0007.bin",1,"data/LC0628.bin","0BA9F4A4D81B0CBE05D802719A2EE8A3CFF0309081994BA9E6F28F73C481AFBB"),
    #("p0008.bin",1,"data/LC0629.bin","1C2130817D147226B6E81F129575DB5B03EFEFCC279CD0886A1677E4F27FC4D7"),
    #("p0009.bin",1,"data/LC0630.bin","517EF000FEDD40E31A6D718DC5FEC5711FFF117FBE403E18D262E3F6A839C615"),
    #("p0010.bin",1,"data/LC0631.bin","7F6B6629EA14DD0CD934B7A36A6074769FE08EE66D8B5F623D3C8021B6FFB771"),
    #("p0011.ms",1,"main.ms","89FFFE6AE01BD804AB43981479A1651C5A3D64AEA34A5E983D4F9E737585A3DA"),
    #("p0012.mat",1,"materials/LC0612.mat","C8704A4E270F8AE0813CD23B0C1CCE77B159361331FB1470DF783A7C4AA6DF8F"),
    #("p0013.mat",1,"materials/LC0622.mat","291ADC637C1E8196A96E459B6694FD2FF8F4F5971CFE9A98EACC5BF75D66791D"),
    #("p0014.mat",1,"materials/LC0624.mat","4134463E7E4D07C3A03D1DFF819CC76136B7FA4F124EAAA076D7DEF1900B9E5B"),
    #("p0015.mat",1,"materials/LC0625.mat","13030DA8B3701B290A224B3F5C7E319338706E2BDE584C105D87030FD36CA43C"),
    #("p0016.mat",1,"materials/LC0626.mat","7EABA24833804DB6AD25C42114BA6030F155B2F83C185E34B428A03118387E2C"),
    #("p0017.mat",1,"materials/LC0627.mat","C623653196F46B8C3BCCBAA63621AF59CEFE319C4945B1A13DDBF9228B6481BF"),
    #("p0018.mat",1,"materials/LC0628.mat","C05FBE57DDDBE95F275D1F325CDAFF1466164EA5A9A3FA16085D6B30DEC8FFFF"),
    #("p0019.mat",1,"materials/LC0629.mat","D2ACA129927C05671EB286BBAC02F3943C7E1AEB3C57A5B88BC00D7E1FC4BD2F"),
    #("p0020.mat",1,"materials/LC0630.mat","D0EFD4C52B07F3EFCAE16CD595D8D815165D0985A2BD0D93903BAFA729B6D479"),
    #("p0021.mat",1,"materials/LC0631.mat","D43D91E12A6BDE5BA155C8FCF4C2F3201AE74A1C4B85E201C6EDDE3727D9570C"),
    #("p0022.ms",1,"materials.ms","A88995D51AFBA9CD9D8F82B76818E52E39FDDF7C7FF5B1BD479D3C48F8EE8628"),
    #("p0023.ms",1,"placement.ms","50BE5B4C4D216FCD5964D8E3A6ADCA7528EAC203ADE9FB30CF9DE8B61359D8D4"),
    #("p0024.ms",1,"native.ms","AD7FFDE9F3E46E67BA8757870137EB7F221EFF87E40C0657A1EAD9BA286AB866"),
    #("p0025.py",1,"VargovToolbar.py","1F9A97A6EFFA24847B2A470537B0BAE03001641644E51E74E18A17C508A7C85C"),
    #("p0026.svg",1,"logo-vargov.design-5.svg","71D2CDA63E0064489189447602ABA6B901AF370E8AC82C61787DF0751C55A295"),
    #("p0027.bmp",4,"VargovDesign3D_16i.bmp","FB185E87682F8C9488DE32CC1103620D06900B12E35F0B98180C0421128DEF91"),
    #("p0028.bmp",4,"VargovDesign3D_16a.bmp","70FB37CF81663E924022D59447EC6F5CD48F45B2C4B3200653D07B6AE6F5E170"),
    #("p0029.bmp",4,"VargovDesign3D_24i.bmp","FB37520569D979B8F26A6CBFE343CA6DADD93C87D165BDAF14676C1E24512E20"),
    #("p0030.bmp",4,"VargovDesign3D_24a.bmp","5C851657CFFB4A7CC08B1D09EC06B49047C3C5A94FE82E1B2F674B736B085A19"),
    #("p0031.mcr",2,"VargovDesign-Vargov3D.mcr","1CD71769292A6FE42563DF16F913D2919860ED6613C074746B8FD7A9D6EEB758"),
    #("p0032.ms",3,"Vargov3D-Toolbar.ms","EC5F065503E9C03B16AC92AC047D94CD8E9772DCF08DB0443AE5ABB4AFEAF344")
  )
  fn digest p = (
    local hash=(dotNetClass "System.Security.Cryptography.SHA256").Create()
    local stream=(dotNetClass "System.IO.File").OpenRead p
    local hex=undefined
    try (hex=(dotNetClass "System.BitConverter").ToString (hash.ComputeHash stream))
    catch (stream.Dispose(); hash.Dispose(); throw())
    stream.Dispose()
    hash.Dispose()
    substituteString hex "-" ""
  )
  local selfPath=dirs[1]+"\\cleanup.ms"
  local selfHash=digest selfPath
  fn performRemove = (
    local removeList=#()
    local folders=#()
    for e in entries do (
      local p=dirs[e[2]]+"\\"+e[3]
      if doesFileExist p do (
        if (digest p)!=e[4] do throw ("File changed. Removal cancelled.\n"+p)
        append removeList p
        if e[2]==1 do appendIfUnique folders (getFilenamePath p)
      )
    )
    if (digest selfPath)!=selfHash do throw "Removal script changed."
    if not maxOps.isInNonInteractiveMode() do (
      local needsManual=false
      try (
        fileIn (dirs[1]+"\\native.ms")
        local seen=Vargov3D_Native.haveButton()
        local after=Vargov3D_Native.run #remove
        if after==undefined then needsManual=seen else needsManual=(after[5]!=0 or (seen and after[2]>=0))
      ) catch(needsManual=true)
      try (python.execute "import sys; _vargov_ui=sys.modules.get('Vargov3D_Toolbar'); _vargov_ui and _vargov_ui.detach()") catch()
      if needsManual do messageBox "Если значок остался, удалите его через Customize. / If the button remains, remove it via Customize." title:"Vargov 3D"
    )
    for p in removeList do if not (deleteFile p) do throw ("Could not remove\n"+p)
    if not (deleteFile selfPath) do throw "Could not remove cleanup.ms"
    for directory in folders do try ((dotNetClass "System.IO.Directory").Delete directory false) catch()
    try ((dotNetClass "System.IO.Directory").Delete dirs[1] false) catch()
    true
  )
  fn confirmRemove = (
    if not (queryBox "Удалить Vargov 3D? / Uninstall Vargov 3D?" title:"Vargov 3D") do return false
    try (
      performRemove()
      messageBox "Готово. Перезапустите 3ds Max. / Removed. Restart 3ds Max." title:"Vargov 3D"
      true
    ) catch (messageBox (getCurrentException() as string) title:"Vargov 3D"; false)
  )
  Vargov3D_Uninstall = confirmRemove
  Vargov3D_UninstallCore = performRemove
)
