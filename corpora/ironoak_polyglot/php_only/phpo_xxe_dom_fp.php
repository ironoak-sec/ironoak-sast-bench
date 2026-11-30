function parseFeedSafe(string $xml): \DOMDocument {
    $doc = new \DOMDocument();
    $doc->loadXML($xml, LIBXML_NONET);
    return $doc;
}
