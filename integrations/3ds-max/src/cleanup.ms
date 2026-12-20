global Vargov3D_Uninstall
global Vargov3D_UninstallCore
global Vargov3D_Native
(
  local dirs=#((getDir #userScripts)+"\\Vargov3D",getDir #userMacros,getDir #userStartupScripts,getDir #userIcons)
  local entries=#(
    #("p0000.ms",1,"assembly.ms","A74B9F2A0025512A19476CE8D21984221DFBEC1C27F71C567F4A956FA5E4633D"),
    #("p0001.svg",1,"Brand.svg","589CA80486FB0ECC776F1137A84700346C86ACB99B5AF619D66F753CEC78757E"),
    #("p0002.json",1,"catalog.json","DC34EBE0DBDC7B8CE110D07AC949E2F103951ABC3A3AFEA5757461B3B48F7639"),
    #("p0003.bin",1,"data/LC0612.bin","2BDA425635D757CF6C21F9CA57096B1B12C6CE86F10762A59DE447D2D5AA1C7A"),
    #("p0004.bin",1,"data/LC0622.bin","B7B0440CBDD35F63EAC039381C852586A97AF23B66A56ECA731F22B32A625ECF"),
    #("p0005.bin",1,"data/LC0624.bin","596F59D6EE16D6DD913C80235C2E4EE78B7E470E88B533A1757E3B1CD6E25720"),
    #("p0006.bin",1,"data/LC0625.bin","2F5B0602204C0DE83E9918FB8B1020EDC5D81759EC84E15C8ADECBBC45339864"),
    #("p0007.bin",1,"data/LC0626.bin","D5008AE9E93C2920206E9BA865191637613EDD75B16AF8381AAB9A94BBFC9AF6"),
    #("p0008.bin",1,"data/LC0627.bin","A47BFE3C29D3906C83520C49C983BA283C6764045C6506C5FBEE91F0C1894E29"),
    #("p0009.bin",1,"data/LC0628.bin","0BA9F4A4D81B0CBE05D802719A2EE8A3CFF0309081994BA9E6F28F73C481AFBB"),
    #("p0010.bin",1,"data/LC0629.bin","1C2130817D147226B6E81F129575DB5B03EFEFCC279CD0886A1677E4F27FC4D7"),
    #("p0011.bin",1,"data/LC0630.bin","517EF000FEDD40E31A6D718DC5FEC5711FFF117FBE403E18D262E3F6A839C615"),
    #("p0012.bin",1,"data/LC0631.bin","7F6B6629EA14DD0CD934B7A36A6074769FE08EE66D8B5F623D3C8021B6FFB771"),
    #("p0013.ttf",1,"fonts/Montserrat-Light.ttf","D7026104EDB5AB273F1F775279826F400B950F1B26698A36C6CBC068E5E15BFB"),
    #("p0014.ttf",1,"fonts/Montserrat-Regular.ttf","CFD236C7EE0264523BC17077165ADCF4E7115FB27B0F94010828903496751046"),
    #("p0015.ttf",1,"fonts/Montserrat-SemiBold.ttf","3314F3173580124D95A76517DF39503C4F3F7438C2B1AFB8209AB7C725BC251F"),
    #("p0016.txt",1,"fonts/OFL.txt","1DFE57FC34170D2DC6EBF349C51F7223344C43AA48FFB8A6F29B764969461606"),
    #("p0017.png",1,"forms/arc.png","28665BC5111F3F46665F68EBD6A1FD57C5C9AA0FFB2D8E37082F6C8D69324765"),
    #("p0018.png",1,"forms/bio.png","60BD501DDAAB27C81BD092593AD1ECAA9EDB3E50DDE2DDFB2369CF7CE6BE3C98"),
    #("p0019.png",1,"forms/bowl.png","8B3481696C4970D3569DFBD2468EA82456045E528A2FC9A19294AAFFBD861E82"),
    #("p0020.png",1,"forms/cascade.png","3886BD87092C68CD17196943FD759C4B38753D6E0E93A2C83B1132DB5808C96A"),
    #("p0021.bin",1,"forms/cloud.bin","03543D4E1FF09E38E31048C03FC445DC5161DDECCC0ADE87329B8281789E10D7"),
    #("p0022.png",1,"forms/cone.png","AF244EE0A3DFE1E9B02A6E2C50A71CD45A08ED2E93EB606DB4DC764D297709DB"),
    #("p0023.png",1,"forms/cube.png","E2A4DB5DF8BA0265BF4DC05891327A24537B5750CC8E1575386AEF6E60CE0021"),
    #("p0024.png",1,"forms/cylinder.png","5924595950D2A85B0A399426CB8ECB07F447CCAC8BB5B209CE8C2DB3B298F07D"),
    #("p0025.png",1,"forms/dome.png","8E4E0A88024CD6DE38424177A43370AE7200B783D091BF6D70F6E465B6F818BB"),
    #("p0026.png",1,"forms/drop.png","15231DDB633A0805DC51B1588D4A97C0055229B66EF4839A351812289FD61D7A"),
    #("p0027.png",1,"forms/frame.png","658DC03597A52FE1DDDBEB7201687AAA37D28F034A8ACD572D40A013B2D6930B"),
    #("p0028.png",1,"forms/helix.png","902869D084CC0CF9A0A505651B1880FC4BC355EB61AA259D0F85E9200C30EE36"),
    #("p0029.png",1,"forms/lens.png","697D6A1EA6875C23429A404E26C41D18FDD07BC8DE37B463F988049D63B7EE9F"),
    #("p0030.png",1,"forms/pyramid.png","CDB9791F7E5C7E0E10DFA15B13CCB34F14B5B4308D64C588B06685492ADE86F5"),
    #("p0031.png",1,"forms/ribbon.png","E3C078F4E1F5BC1DC7B74C683888684DF57A653E7089DECEC9C83DD26DB981ED"),
    #("p0032.png",1,"forms/ring.png","3072A850B3E98311EBCE23CA612C30D6E7D25BAE7F49BB591066E21E2856A4D1"),
    #("p0033.png",1,"forms/sphere.png","2E42856FF6E092C1B094A8C305CA83CCC13BB4C8E1274667F12A7DC68A1A8D27"),
    #("p0034.png",1,"forms/spiral.png","D1A15413C520CA993D71A0B6B129F362E2A7836052F49E7F8283A97A1DBB620C"),
    #("p0035.png",1,"forms/tiers.png","D7353643337F37BC66097CE1DB7DA9F364654A7BD35D216BC60B04447342FCD2"),
    #("p0036.png",1,"forms/vortex.png","5B7091E9DCDAEF115739DCFAC10DA3F3105583F8678A1312EE37C96CDF28D141"),
    #("p0037.png",1,"forms/wave.png","9FDB0A7AEAA6C3FD0CCDCDB9900DEEDA50661BCCBCCD1C1BC6412B8AF7D3C1B5"),
    #("p0038.png",1,"forms/wedge.png","E2B288A1CEB54C6A4FEED9F1A84F4501A808E063A5FDE17D6948050D005E0214"),
    #("p0039.ms",1,"main.ms","975E3B920D9111183205880E6D8357F646E4E17750CDE9DC4FF3967742D1E5E8"),
    #("p0040.mat",1,"materials/LC0612.mat","C8704A4E270F8AE0813CD23B0C1CCE77B159361331FB1470DF783A7C4AA6DF8F"),
    #("p0041.mat",1,"materials/LC0622.mat","291ADC637C1E8196A96E459B6694FD2FF8F4F5971CFE9A98EACC5BF75D66791D"),
    #("p0042.mat",1,"materials/LC0624.mat","4134463E7E4D07C3A03D1DFF819CC76136B7FA4F124EAAA076D7DEF1900B9E5B"),
    #("p0043.mat",1,"materials/LC0625.mat","13030DA8B3701B290A224B3F5C7E319338706E2BDE584C105D87030FD36CA43C"),
    #("p0044.mat",1,"materials/LC0626.mat","7EABA24833804DB6AD25C42114BA6030F155B2F83C185E34B428A03118387E2C"),
    #("p0045.mat",1,"materials/LC0627.mat","C623653196F46B8C3BCCBAA63621AF59CEFE319C4945B1A13DDBF9228B6481BF"),
    #("p0046.mat",1,"materials/LC0628.mat","C05FBE57DDDBE95F275D1F325CDAFF1466164EA5A9A3FA16085D6B30DEC8FFFF"),
    #("p0047.mat",1,"materials/LC0629.mat","D2ACA129927C05671EB286BBAC02F3943C7E1AEB3C57A5B88BC00D7E1FC4BD2F"),
    #("p0048.mat",1,"materials/LC0630.mat","D0EFD4C52B07F3EFCAE16CD595D8D815165D0985A2BD0D93903BAFA729B6D479"),
    #("p0049.mat",1,"materials/LC0631.mat","D43D91E12A6BDE5BA155C8FCF4C2F3201AE74A1C4B85E201C6EDDE3727D9570C"),
    #("p0050.ms",1,"materials.ms","A88995D51AFBA9CD9D8F82B76818E52E39FDDF7C7FF5B1BD479D3C48F8EE8628"),
    #("p0051.py",1,"VargovCloud.py","5B21A368869958D36C964E5D00C973C0260A3BEEE14D9A2E5207DFCB3FC03063"),
    #("p0052.py",1,"VargovDialog.py","D7C72328625A4F03D065688E8E4FE07633FCB005F57633A0CC6DD3082133910D"),
    #("p0053.py",1,"VargovLaunch.py","211B024E795096644804B55DA3F2A7C45673C16C0C6FC253597470F34F82C08F"),
    #("p0054.ms",1,"placement.ms","50BE5B4C4D216FCD5964D8E3A6ADCA7528EAC203ADE9FB30CF9DE8B61359D8D4"),
    #("p0055.ms",1,"native.ms","39D285734AB40AB9C405E453913BF292EF5DD5C9BBD6074D225DAD4C7F79C207"),
    #("p0056.py",1,"VargovToolbar.py","EE52516E5628588D3662927A6C10A09CE8EC3F325DF671D41B3333293A43B57E"),
    #("p0057.svg",1,"logo-vargov.design-5.svg","71D2CDA63E0064489189447602ABA6B901AF370E8AC82C61787DF0751C55A295"),
    #("p0058.svg",1,"VargovDesign3D.svg","37FB6D4AAAA031FA0BFFCE07FC45B6387350B3C854C8A66AD30DC24C9A3FEF2A"),
    #("p0059.bmp",4,"VargovDesign3D_16i.bmp","C5BD3754A33D9AAE1E2EAE962A180C6653B16E66A4E1477E80B66EF7799EAD7C"),
    #("p0060.bmp",4,"VargovDesign3D_16a.bmp","CD1229A3158ED52068FE25D69E698DC4D395DADB193FD4A5CEC0B96E8FC343EE"),
    #("p0061.bmp",4,"VargovDesign3D_24i.bmp","D1144B8CDE5A959C494268F0B8496F461F9903B5FDB0CF29DFE740F50E8AD500"),
    #("p0062.bmp",4,"VargovDesign3D_24a.bmp","98D84FB0BE21352F5864DACD7F4B153073CB9C2C5F5AD740F8A07BA6592052A0"),
    #("p0063.mcr",2,"VargovDesign-Vargov3D.mcr","1CD71769292A6FE42563DF16F913D2919860ED6613C074746B8FD7A9D6EEB758"),
    #("p0064.ms",3,"Vargov3D-Toolbar.ms","EC5F065503E9C03B16AC92AC047D94CD8E9772DCF08DB0443AE5ABB4AFEAF344")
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
      try (python.execute "import sys; _vgdialog=sys.modules.get('Vargov3D_Dialog'); _vgdialog and getattr(_vgdialog,'window',None) and _vgdialog.window.close()") catch()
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
