# FR : Valider les sujets avec les DTD OASIS locales, sans accès réseau.
# EN: Validate topics against local OASIS DTDs, without network access.
param(
    [Parameter(Mandatory = $true)][string]$Grammars,
    [Parameter(Mandatory = $true)][string]$FileList
)
$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)

# FR : Résoudre les quatre DTD du profil vers la copie officielle vérifiée.
# EN: Resolve the profile's four DTDs to the verified official copy.
Add-Type -TypeDefinition @"
using System;
using System.IO;
using System.Xml;
public sealed class Sw233DitaResolver : XmlUrlResolver {
    private readonly string root;
    public Sw233DitaResolver(string directory) {
        root = Path.GetFullPath(directory).TrimEnd(Path.DirectorySeparatorChar);
    }
    public override Uri ResolveUri(Uri baseUri, string relativeUri) {
        string leaf = Path.GetFileName(relativeUri);
        if (leaf == "concept.dtd" || leaf == "task.dtd" ||
            leaf == "reference.dtd" || leaf == "map.dtd") {
            return new Uri(Path.Combine(root, "dtd", "technicalContent", "dtd", leaf));
        }
        return base.ResolveUri(baseUri, relativeUri);
    }
    public override object GetEntity(Uri uri, string role, Type returnType) {
        if (!uri.IsFile) throw new XmlException("Network DTD access is disabled.");
        string path = Path.GetFullPath(uri.LocalPath);
        if (!path.StartsWith(root + Path.DirectorySeparatorChar,
                             StringComparison.OrdinalIgnoreCase))
            throw new XmlException("DTD resource outside the grammar folder.");
        return File.OpenRead(path);
    }
}
"@
$settings = [System.Xml.XmlReaderSettings]::new()
$settings.DtdProcessing = [System.Xml.DtdProcessing]::Parse
$settings.ValidationType = [System.Xml.ValidationType]::DTD
$settings.XmlResolver = [Sw233DitaResolver]::new($Grammars)
# FR : Les modules DITA développent de nombreuses entités de paramètres.
# EN: DITA modules expand many parameter entities.
# FR : Garder une limite explicite ; la copie officielle est contrôlée avant l'appel.
# EN: Keep an explicit limit; the official copy is checked before invocation.
$settings.MaxCharactersFromEntities = 50000000
$settings.add_ValidationEventHandler({
    param($sender, $eventArgs)
    throw [System.Xml.XmlException]::new($eventArgs.Message)
})
$files = Get-Content -LiteralPath $FileList -Raw -Encoding UTF8 | ConvertFrom-Json
$count = 0
foreach ($file in $files) {
    $reader = $null
    $inputReader = [System.IO.StringReader]::new([System.IO.File]::ReadAllText([string]$file))
    try {
        $reader = [System.Xml.XmlReader]::Create($inputReader, $settings, ([Uri]::new([string]$file)).AbsoluteUri)
        while ($reader.Read()) { }
        $count++
    } finally {
        if ($null -ne $reader) { $reader.Dispose() }
        $inputReader.Dispose()
    }
}
@{ dtd_validated = $count; engine = 'System.Xml'; network = 'disabled' } | ConvertTo-Json -Compress
