# Dictionary mit Elementstärken: keys schlagen die values gut
ELEMENT_STAERKEN = {
    "Normal": [],
    "Feuer": ["Pflanze", "Eis", "Käfer", "Stahl"],
    "Wasser": ["Feuer", "Boden", "Gestein"],
    "Pflanze": ["Wasser", "Boden", "Gestein"],
    "Elektro": ["Wasser", "Flug"],
    "Eis": ["Pflanze", "Boden", "Flug", "Drache"],
    "Kampf": ["Normal", "Eis", "Gestein", "Unlicht", "Stahl"],
    "Gift": ["Pflanze", "Fee"],
    "Boden": ["Feuer", "Elektro", "Gift", "Gestein", "Stahl"],
    "Flug": ["Pflanze", "Kampf", "Käfer"],
    "Psycho": ["Kampf", "Gift"],
    "Käfer": ["Pflanze", "Psycho", "Unlicht"],
    "Gestein": ["Feuer", "Eis", "Flug", "Käfer"],
    "Geist": ["Psycho", "Geist"],
    "Drache": ["Drache"],
    "Unlicht": ["Psycho", "Geist"],
    "Stahl": ["Eis", "Gestein", "Fee"],
    "Fee": ["Kampf", "Drache", "Unlicht"]
}

# Dictionary mit Elementschwächen: keys sind schlecht gegen die values
ELEMENT_SCHWAECHEN = {
    "Normal": ["Kampf"],
    "Feuer": ["Wasser", "Boden", "Gestein"],
    "Wasser": ["Elektro", "Pflanze"],
    "Pflanze": ["Feuer", "Eis", "Gift", "Flug", "Käfer"],
    "Elektro": ["Boden"],
    "Eis": ["Feuer", "Kampf", "Gestein", "Stahl"],
    "Kampf": ["Flug", "Psycho", "Fee"],
    "Gift": ["Boden", "Psycho"],
    "Boden": ["Wasser", "Pflanze", "Eis"],
    "Flug": ["Elektro", "Eis", "Gestein"],
    "Psycho": ["Käfer", "Geist", "Unlicht"],
    "Käfer": ["Feuer", "Flug", "Gestein"],
    "Gestein": ["Wasser", "Pflanze", "Kampf", "Boden", "Stahl"],
    "Geist": ["Geist", "Unlicht"],
    "Drache": ["Eis", "Drache", "Fee"],
    "Unlicht": ["Kampf", "Käfer", "Fee"],
    "Stahl": ["Feuer", "Kampf", "Boden"],
    "Fee": ["Gift", "Stahl"]
}
