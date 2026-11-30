function parseFeed(string $xml): \DOMDocument {
    $doc = new \DOMDocument();
    $doc->loadXML($xml, LIBXML_NOENT | LIBXML_DTDLOAD);
    return $doc;
}
