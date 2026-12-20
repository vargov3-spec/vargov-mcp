# Vargov 3D. ASCII, Python 2.7/3.x, one-shot installer. No files outside the
# four Max user folders. Read all facts before making changes. Keep originals
# beside the target until the refreshed main window has opened successfully.
def _vargov_install():
    import os, sys, types, hashlib, tempfile
    from pymxs import runtime as rt

    current = [['p0000.ms', 1, 'assembly.ms', '86AF715608DB92348FB82B6F6BDBD381ED86F02D772A8D5E9C0EED1C261B0494'], ['p0001.svg', 1, 'Brand.svg', '589CA80486FB0ECC776F1137A84700346C86ACB99B5AF619D66F753CEC78757E'], ['p0002.json', 1, 'catalog.json', 'DC34EBE0DBDC7B8CE110D07AC949E2F103951ABC3A3AFEA5757461B3B48F7639'], ['p0003.bin', 1, 'data/LC0612.bin', '2BDA425635D757CF6C21F9CA57096B1B12C6CE86F10762A59DE447D2D5AA1C7A'], ['p0004.bin', 1, 'data/LC0622.bin', 'B7B0440CBDD35F63EAC039381C852586A97AF23B66A56ECA731F22B32A625ECF'], ['p0005.bin', 1, 'data/LC0624.bin', '596F59D6EE16D6DD913C80235C2E4EE78B7E470E88B533A1757E3B1CD6E25720'], ['p0006.bin', 1, 'data/LC0625.bin', '2F5B0602204C0DE83E9918FB8B1020EDC5D81759EC84E15C8ADECBBC45339864'], ['p0007.bin', 1, 'data/LC0626.bin', 'D5008AE9E93C2920206E9BA865191637613EDD75B16AF8381AAB9A94BBFC9AF6'], ['p0008.bin', 1, 'data/LC0627.bin', 'A47BFE3C29D3906C83520C49C983BA283C6764045C6506C5FBEE91F0C1894E29'], ['p0009.bin', 1, 'data/LC0628.bin', '0BA9F4A4D81B0CBE05D802719A2EE8A3CFF0309081994BA9E6F28F73C481AFBB'], ['p0010.bin', 1, 'data/LC0629.bin', '1C2130817D147226B6E81F129575DB5B03EFEFCC279CD0886A1677E4F27FC4D7'], ['p0011.bin', 1, 'data/LC0630.bin', '517EF000FEDD40E31A6D718DC5FEC5711FFF117FBE403E18D262E3F6A839C615'], ['p0012.bin', 1, 'data/LC0631.bin', '7F6B6629EA14DD0CD934B7A36A6074769FE08EE66D8B5F623D3C8021B6FFB771'], ['p0013.ttf', 1, 'fonts/Montserrat-Light.ttf', 'D7026104EDB5AB273F1F775279826F400B950F1B26698A36C6CBC068E5E15BFB'], ['p0014.ttf', 1, 'fonts/Montserrat-Regular.ttf', 'CFD236C7EE0264523BC17077165ADCF4E7115FB27B0F94010828903496751046'], ['p0015.ttf', 1, 'fonts/Montserrat-SemiBold.ttf', '3314F3173580124D95A76517DF39503C4F3F7438C2B1AFB8209AB7C725BC251F'], ['p0016.txt', 1, 'fonts/OFL.txt', '1DFE57FC34170D2DC6EBF349C51F7223344C43AA48FFB8A6F29B764969461606'], ['p0017.png', 1, 'forms/arc.png', '28665BC5111F3F46665F68EBD6A1FD57C5C9AA0FFB2D8E37082F6C8D69324765'], ['p0018.png', 1, 'forms/bio.png', '60BD501DDAAB27C81BD092593AD1ECAA9EDB3E50DDE2DDFB2369CF7CE6BE3C98'], ['p0019.png', 1, 'forms/bowl.png', '8B3481696C4970D3569DFBD2468EA82456045E528A2FC9A19294AAFFBD861E82'], ['p0020.png', 1, 'forms/cascade.png', '3886BD87092C68CD17196943FD759C4B38753D6E0E93A2C83B1132DB5808C96A'], ['p0021.bin', 1, 'forms/cloud.bin', '03543D4E1FF09E38E31048C03FC445DC5161DDECCC0ADE87329B8281789E10D7'], ['p0022.png', 1, 'forms/cone.png', 'AF244EE0A3DFE1E9B02A6E2C50A71CD45A08ED2E93EB606DB4DC764D297709DB'], ['p0023.png', 1, 'forms/cube.png', 'E2A4DB5DF8BA0265BF4DC05891327A24537B5750CC8E1575386AEF6E60CE0021'], ['p0024.png', 1, 'forms/cylinder.png', '5924595950D2A85B0A399426CB8ECB07F447CCAC8BB5B209CE8C2DB3B298F07D'], ['p0025.png', 1, 'forms/dome.png', '8E4E0A88024CD6DE38424177A43370AE7200B783D091BF6D70F6E465B6F818BB'], ['p0026.png', 1, 'forms/drop.png', '15231DDB633A0805DC51B1588D4A97C0055229B66EF4839A351812289FD61D7A'], ['p0027.png', 1, 'forms/frame.png', '658DC03597A52FE1DDDBEB7201687AAA37D28F034A8ACD572D40A013B2D6930B'], ['p0028.png', 1, 'forms/helix.png', '902869D084CC0CF9A0A505651B1880FC4BC355EB61AA259D0F85E9200C30EE36'], ['p0029.png', 1, 'forms/lens.png', '697D6A1EA6875C23429A404E26C41D18FDD07BC8DE37B463F988049D63B7EE9F'], ['p0030.png', 1, 'forms/pyramid.png', 'CDB9791F7E5C7E0E10DFA15B13CCB34F14B5B4308D64C588B06685492ADE86F5'], ['p0031.png', 1, 'forms/ribbon.png', 'E3C078F4E1F5BC1DC7B74C683888684DF57A653E7089DECEC9C83DD26DB981ED'], ['p0032.png', 1, 'forms/ring.png', '3072A850B3E98311EBCE23CA612C30D6E7D25BAE7F49BB591066E21E2856A4D1'], ['p0033.png', 1, 'forms/sphere.png', '2E42856FF6E092C1B094A8C305CA83CCC13BB4C8E1274667F12A7DC68A1A8D27'], ['p0034.png', 1, 'forms/spiral.png', 'D1A15413C520CA993D71A0B6B129F362E2A7836052F49E7F8283A97A1DBB620C'], ['p0035.png', 1, 'forms/tiers.png', 'D7353643337F37BC66097CE1DB7DA9F364654A7BD35D216BC60B04447342FCD2'], ['p0036.png', 1, 'forms/vortex.png', '5B7091E9DCDAEF115739DCFAC10DA3F3105583F8678A1312EE37C96CDF28D141'], ['p0037.png', 1, 'forms/wave.png', '9FDB0A7AEAA6C3FD0CCDCDB9900DEEDA50661BCCBCCD1C1BC6412B8AF7D3C1B5'], ['p0038.png', 1, 'forms/wedge.png', 'E2B288A1CEB54C6A4FEED9F1A84F4501A808E063A5FDE17D6948050D005E0214'], ['p0039.ms', 1, 'main.ms', '975E3B920D9111183205880E6D8357F646E4E17750CDE9DC4FF3967742D1E5E8'], ['p0040.mat', 1, 'materials/LC0612.mat', 'C8704A4E270F8AE0813CD23B0C1CCE77B159361331FB1470DF783A7C4AA6DF8F'], ['p0041.mat', 1, 'materials/LC0622.mat', '291ADC637C1E8196A96E459B6694FD2FF8F4F5971CFE9A98EACC5BF75D66791D'], ['p0042.mat', 1, 'materials/LC0624.mat', '4134463E7E4D07C3A03D1DFF819CC76136B7FA4F124EAAA076D7DEF1900B9E5B'], ['p0043.mat', 1, 'materials/LC0625.mat', '13030DA8B3701B290A224B3F5C7E319338706E2BDE584C105D87030FD36CA43C'], ['p0044.mat', 1, 'materials/LC0626.mat', '7EABA24833804DB6AD25C42114BA6030F155B2F83C185E34B428A03118387E2C'], ['p0045.mat', 1, 'materials/LC0627.mat', 'C623653196F46B8C3BCCBAA63621AF59CEFE319C4945B1A13DDBF9228B6481BF'], ['p0046.mat', 1, 'materials/LC0628.mat', 'C05FBE57DDDBE95F275D1F325CDAFF1466164EA5A9A3FA16085D6B30DEC8FFFF'], ['p0047.mat', 1, 'materials/LC0629.mat', 'D2ACA129927C05671EB286BBAC02F3943C7E1AEB3C57A5B88BC00D7E1FC4BD2F'], ['p0048.mat', 1, 'materials/LC0630.mat', 'D0EFD4C52B07F3EFCAE16CD595D8D815165D0985A2BD0D93903BAFA729B6D479'], ['p0049.mat', 1, 'materials/LC0631.mat', 'D43D91E12A6BDE5BA155C8FCF4C2F3201AE74A1C4B85E201C6EDDE3727D9570C'], ['p0050.ms', 1, 'materials.ms', 'A88995D51AFBA9CD9D8F82B76818E52E39FDDF7C7FF5B1BD479D3C48F8EE8628'], ['p0051.py', 1, 'VargovCloud.py', '5B21A368869958D36C964E5D00C973C0260A3BEEE14D9A2E5207DFCB3FC03063'], ['p0052.py', 1, 'VargovDialog.py', 'D6750F9E6F7CD4EDBCB528240D44449D3C94F1D0AB47AB50EBED8D2B251FDF4E'], ['p0053.py', 1, 'VargovLaunch.py', '211B024E795096644804B55DA3F2A7C45673C16C0C6FC253597470F34F82C08F'], ['p0054.ms', 1, 'placement.ms', '09E62D822BEFCE3F699EE65AA34F569ED6DFC53E6DE4DEDA9F9E66D6A9606E7A'], ['p0055.ms', 1, 'native.ms', '39D285734AB40AB9C405E453913BF292EF5DD5C9BBD6074D225DAD4C7F79C207'], ['p0056.py', 1, 'VargovToolbar.py', 'EE52516E5628588D3662927A6C10A09CE8EC3F325DF671D41B3333293A43B57E'], ['p0057.svg', 1, 'logo-vargov.design-5.svg', '71D2CDA63E0064489189447602ABA6B901AF370E8AC82C61787DF0751C55A295'], ['p0058.svg', 1, 'VargovDesign3D.svg', '37FB6D4AAAA031FA0BFFCE07FC45B6387350B3C854C8A66AD30DC24C9A3FEF2A'], ['p0059.bmp', 4, 'VargovDesign3D_16i.bmp', 'C5BD3754A33D9AAE1E2EAE962A180C6653B16E66A4E1477E80B66EF7799EAD7C'], ['p0060.bmp', 4, 'VargovDesign3D_16a.bmp', 'CD1229A3158ED52068FE25D69E698DC4D395DADB193FD4A5CEC0B96E8FC343EE'], ['p0061.bmp', 4, 'VargovDesign3D_24i.bmp', 'D1144B8CDE5A959C494268F0B8496F461F9903B5FDB0CF29DFE740F50E8AD500'], ['p0062.bmp', 4, 'VargovDesign3D_24a.bmp', '98D84FB0BE21352F5864DACD7F4B153073CB9C2C5F5AD740F8A07BA6592052A0'], ['p0063.mcr', 2, 'VargovDesign-Vargov3D.mcr', '1CD71769292A6FE42563DF16F913D2919860ED6613C074746B8FD7A9D6EEB758'], ['p0064.ms', 3, 'Vargov3D-Toolbar.ms', 'EC5F065503E9C03B16AC92AC047D94CD8E9772DCF08DB0443AE5ABB4AFEAF344'], ['p0065.ms', 1, 'cleanup.ms', 'C620592CF4576802A19FAB9A03E18B3709C032EEF2518C77EE77295DFF174523']]
    previous = [['p0000.ms', 1, 'assembly.ms', 'E4A2B2D4D8C2BBA6A8A69F3F33DEAA481B4001A4C0B9CFDD32F5BA72249BD148'], ['p0001.bin', 1, 'data/LC0612.bin', '2BDA425635D757CF6C21F9CA57096B1B12C6CE86F10762A59DE447D2D5AA1C7A'], ['p0002.bin', 1, 'data/LC0622.bin', 'B7B0440CBDD35F63EAC039381C852586A97AF23B66A56ECA731F22B32A625ECF'], ['p0003.bin', 1, 'data/LC0624.bin', '596F59D6EE16D6DD913C80235C2E4EE78B7E470E88B533A1757E3B1CD6E25720'], ['p0004.bin', 1, 'data/LC0625.bin', '2F5B0602204C0DE83E9918FB8B1020EDC5D81759EC84E15C8ADECBBC45339864'], ['p0005.bin', 1, 'data/LC0626.bin', 'D5008AE9E93C2920206E9BA865191637613EDD75B16AF8381AAB9A94BBFC9AF6'], ['p0006.bin', 1, 'data/LC0627.bin', 'A47BFE3C29D3906C83520C49C983BA283C6764045C6506C5FBEE91F0C1894E29'], ['p0007.bin', 1, 'data/LC0628.bin', '0BA9F4A4D81B0CBE05D802719A2EE8A3CFF0309081994BA9E6F28F73C481AFBB'], ['p0008.bin', 1, 'data/LC0629.bin', '1C2130817D147226B6E81F129575DB5B03EFEFCC279CD0886A1677E4F27FC4D7'], ['p0009.bin', 1, 'data/LC0630.bin', '517EF000FEDD40E31A6D718DC5FEC5711FFF117FBE403E18D262E3F6A839C615'], ['p0010.bin', 1, 'data/LC0631.bin', '7F6B6629EA14DD0CD934B7A36A6074769FE08EE66D8B5F623D3C8021B6FFB771'], ['p0011.ms', 1, 'main.ms', '89FFFE6AE01BD804AB43981479A1651C5A3D64AEA34A5E983D4F9E737585A3DA'], ['p0012.mat', 1, 'materials/LC0612.mat', 'C8704A4E270F8AE0813CD23B0C1CCE77B159361331FB1470DF783A7C4AA6DF8F'], ['p0013.mat', 1, 'materials/LC0622.mat', '291ADC637C1E8196A96E459B6694FD2FF8F4F5971CFE9A98EACC5BF75D66791D'], ['p0014.mat', 1, 'materials/LC0624.mat', '4134463E7E4D07C3A03D1DFF819CC76136B7FA4F124EAAA076D7DEF1900B9E5B'], ['p0015.mat', 1, 'materials/LC0625.mat', '13030DA8B3701B290A224B3F5C7E319338706E2BDE584C105D87030FD36CA43C'], ['p0016.mat', 1, 'materials/LC0626.mat', '7EABA24833804DB6AD25C42114BA6030F155B2F83C185E34B428A03118387E2C'], ['p0017.mat', 1, 'materials/LC0627.mat', 'C623653196F46B8C3BCCBAA63621AF59CEFE319C4945B1A13DDBF9228B6481BF'], ['p0018.mat', 1, 'materials/LC0628.mat', 'C05FBE57DDDBE95F275D1F325CDAFF1466164EA5A9A3FA16085D6B30DEC8FFFF'], ['p0019.mat', 1, 'materials/LC0629.mat', 'D2ACA129927C05671EB286BBAC02F3943C7E1AEB3C57A5B88BC00D7E1FC4BD2F'], ['p0020.mat', 1, 'materials/LC0630.mat', 'D0EFD4C52B07F3EFCAE16CD595D8D815165D0985A2BD0D93903BAFA729B6D479'], ['p0021.mat', 1, 'materials/LC0631.mat', 'D43D91E12A6BDE5BA155C8FCF4C2F3201AE74A1C4B85E201C6EDDE3727D9570C'], ['p0022.ms', 1, 'materials.ms', 'A88995D51AFBA9CD9D8F82B76818E52E39FDDF7C7FF5B1BD479D3C48F8EE8628'], ['p0023.ms', 1, 'placement.ms', '50BE5B4C4D216FCD5964D8E3A6ADCA7528EAC203ADE9FB30CF9DE8B61359D8D4'], ['p0024.ms', 1, 'native.ms', 'AD7FFDE9F3E46E67BA8757870137EB7F221EFF87E40C0657A1EAD9BA286AB866'], ['p0025.py', 1, 'VargovToolbar.py', '1F9A97A6EFFA24847B2A470537B0BAE03001641644E51E74E18A17C508A7C85C'], ['p0026.svg', 1, 'logo-vargov.design-5.svg', '71D2CDA63E0064489189447602ABA6B901AF370E8AC82C61787DF0751C55A295'], ['p0027.bmp', 4, 'VargovDesign3D_16i.bmp', 'FB185E87682F8C9488DE32CC1103620D06900B12E35F0B98180C0421128DEF91'], ['p0028.bmp', 4, 'VargovDesign3D_16a.bmp', '70FB37CF81663E924022D59447EC6F5CD48F45B2C4B3200653D07B6AE6F5E170'], ['p0029.bmp', 4, 'VargovDesign3D_24i.bmp', 'FB37520569D979B8F26A6CBFE343CA6DADD93C87D165BDAF14676C1E24512E20'], ['p0030.bmp', 4, 'VargovDesign3D_24a.bmp', '5C851657CFFB4A7CC08B1D09EC06B49047C3C5A94FE82E1B2F674B736B085A19'], ['p0031.mcr', 2, 'VargovDesign-Vargov3D.mcr', '1CD71769292A6FE42563DF16F913D2919860ED6613C074746B8FD7A9D6EEB758'], ['p0032.ms', 3, 'Vargov3D-Toolbar.ms', 'EC5F065503E9C03B16AC92AC047D94CD8E9772DCF08DB0443AE5ABB4AFEAF344'], ['p0033.ms', 1, 'cleanup.ms', 'E346F7F9338F3AC2AB3ACBF8E9322CFB427BB3B190795377079DC2B41421BA7A']]
    also = [(1, 'assembly.ms', 'A74B9F2A0025512A19476CE8D21984221DFBEC1C27F71C567F4A956FA5E4633D'), (1, 'VargovDialog.py', 'C59DAE7ED951C1F5749532BA2BCA0757BCD42EEE67C753F1F1383CA3C3C1C587'), (1, 'cleanup.ms', 'F7AB16121F94FAFE020AC8D8C25F17BEEDCF1B60FB454B3D0B6F3698FAC91420'), (1, 'assembly.ms', 'A74B9F2A0025512A19476CE8D21984221DFBEC1C27F71C567F4A956FA5E4633D'), (1, 'VargovDialog.py', 'D7C72328625A4F03D065688E8E4FE07633FCB005F57633A0CC6DD3082133910D'), (1, 'cleanup.ms', 'ED3A1699A281A3DE3D16D962D87840C8C2AE14739A85EB68BC72EFEE133A952A')]
    key = 'Vargov3D_InstallTransaction'
    if key in sys.modules:
        raise RuntimeError('Installation already in progress')
    mod = types.ModuleType(key)
    def text_path(p):
        if isinstance(p, bytes):
            return p.decode(sys.getfilesystemencoding())
        return p

    root = text_path(rt.Vargov3D_UpdateRoot)
    dirs = [None, os.path.join(rt.getDir(rt.Name('userScripts')), 'Vargov3D'),
            rt.getDir(rt.Name('userMacros')), rt.getDir(rt.Name('userStartupScripts')),
            rt.getDir(rt.Name('userIcons'))]
    dirs = [None] + [text_path(d) for d in dirs[1:]]
    if not all(d and os.path.isabs(d) for d in dirs[1:]):
        raise RuntimeError('The user profile is missing a folder')
    old = dict(((s, n.lower()), h) for a, s, n, h in previous)
    wanted = set((s, n.lower()) for a, s, n, h in current)
    plans, folders, warnings = [], [], []
    verified_old = False
    needs_old = False
    had_macro = False
    had_startup = False

    def digest(p):
        h = hashlib.sha256()
        with open(p, 'rb') as f:
            for data in iter(lambda: f.read(131072), b''):
                h.update(data)
        return h.hexdigest().upper()

    def checked(p):
        if os.path.islink(p):
            raise IOError('Linked path: ' + p)
        if os.name == 'nt':
            import ctypes
            attrs = ctypes.windll.kernel32.GetFileAttributesW(ctypes.c_wchar_p(p))
            if attrs == -1 or attrs & 1024:
                raise IOError('Unreadable or linked path: ' + p)

    def state(p):
        if not os.path.lexists(p):
            return None
        checked(p)
        if not os.path.isfile(p):
            raise IOError('Expected a file: ' + p)
        return digest(p)

    def destination(s, name):
        p = dirs[s]
        for part in name.split('/'):
            if os.path.lexists(p):
                checked(p)
                if not os.path.isdir(p):
                    raise IOError('Expected a folder: ' + p)
            p = os.path.join(p, part)
        return p

    def plan(src, dst, before, after):
        plans.append(dict(src=src, dst=dst, before=before, after=after,
                          stage=None, backup=None, moved=False, written=False))

    # An exact digest at this exact path is mandatory. No wildcards.
    for alias, section, name, expected in current:
        src = os.path.join(root, alias)
        if state(src) != expected:
            raise IOError('Invalid package: ' + alias)
        path = destination(section, name)
        existing = state(path)
        prior = old.get((section, name.lower()))
        if existing is not None:
            known = existing == prior or (section, name, existing) in also
            if existing != expected and not known:
                raise IOError('Existing file was modified. No changes: ' + path)
            if section == 1 and name in ('main.ms','cleanup.ms') and known:
                verified_old = True
            if section == 2:
                had_macro = True
            if section == 3:
                had_startup = True
        if existing != expected:
            if existing is not None:
                needs_old = True
            plan(src, path, existing, expected)
    if needs_old and not verified_old:
        raise IOError('Previous installation could not be verified')
    # Retire only unchanged obsolete files from a verified previous release.
    if verified_old:
        for alias, section, name, expected in previous:
            if (section, name.lower()) not in wanted:
                path = destination(section, name)
                if state(path) == expected:
                    plan(None, path, expected, None)

    def ensure_folder(folder):
        if os.path.isdir(folder):
            checked(folder)
            return
        parent = os.path.dirname(folder)
        if parent == folder:
            raise IOError('Folder unavailable: ' + folder)
        ensure_folder(parent)
        os.mkdir(folder)
        folders.append(folder)

    def move(src, dst):
        if os.path.lexists(dst):
            raise IOError('File appeared during installation: ' + dst)
        # On Windows os.rename refuses to overwrite the target.
        os.rename(src, dst)

    def finish(commit):
        try:
            for item in reversed(plans):
                dst = item['dst']
                bak = item['backup']
                stage = item['stage']
                try:
                    if not commit and item['written']:
                        if state(dst) == item['after']:
                            os.remove(dst)
                        elif os.path.lexists(dst):
                            raise IOError('Changed after install')
                    if item['moved']:
                        if commit:
                            if state(bak) != item['before']:
                                raise IOError('Changed backup')
                            os.remove(bak)
                        else:
                            move(bak, dst)
                except Exception:
                    warnings.append(bak if bak and os.path.lexists(bak) else dst)
                if stage and os.path.lexists(stage):
                    try:
                        os.remove(stage)
                    except Exception:
                        warnings.append(stage)
            if not commit:
                for folder in reversed(folders):
                    try:
                        os.rmdir(folder)
                    except OSError:
                        pass
        finally:
            sys.modules.pop(key, None)
            rt.Vargov3D_UpdateNotice = u'\n'.join(warnings)
            rt.Vargov3D_UpdateActive = False

    try:
        # Write private staging files on each destination volume first.
        for item in plans:
            folder = os.path.dirname(item['dst'])
            ensure_folder(folder)
            if item['src'] is not None:
                fd, stage = tempfile.mkstemp(prefix='vg3-', suffix='.tmp', dir=folder)
                item['stage'] = stage
                with os.fdopen(fd, 'wb') as dst:
                    with open(item['src'], 'rb') as src:
                        for data in iter(lambda: src.read(131072), b''):
                            dst.write(data)
                if state(stage) != item['after']:
                    raise IOError('Staging failed: ' + item['dst'])
        for item in plans:
            dst = item['dst']
            if state(dst) != item['before']:
                raise IOError('File changed during installation: ' + dst)
            if item['before'] is not None:
                import uuid
                backup = os.path.join(os.path.dirname(dst), 'vg3-' + uuid.uuid4().hex + '.bak')
                move(dst, backup)
                item['backup'], item['moved'] = backup, True
                if state(backup) != item['before']:
                    raise IOError('Backup verification failed: ' + backup)
            if item['stage']:
                move(item['stage'], dst)
                item['stage'], item['written'] = None, True
                if state(dst) != item['after']:
                    raise IOError('Write verification failed: ' + dst)
        mod.finish = finish
        sys.modules[key] = mod
        rt.Vargov3D_NeedMacro = not had_macro
        rt.Vargov3D_NeedToolbar = not had_startup
        rt.Vargov3D_IconsUpdated = any(p['dst'].lower().endswith('.bmp') for p in plans)
        rt.Vargov3D_UpdateActive = True
    except Exception:
        finish(False)
        raise

_vargov_install()
