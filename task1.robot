*** Settings ***
Documentation  weekly assessment task1
Library  SeleniumLibrary
Library    XML
*** Variables ***
${url}  https://www.myntra.com/
*** Test Cases ***
Myntra Automation
    Open Browser  ${url}  chrome
    Maximize Browser Window
    Mouse Over    xpath=//div[@data-reactid="179"]
    Sleep    2s
    Click Element    xpath=//ul[@class="desktop-navBlock"]/descendant::a[text()="Lehenga Cholis"]
    Sleep    2s
    Scroll Element Into View    xpath=//div[@class="vertical-filters-filters"]/child::span[text()="Color"]
    Sleep    2s
    Click Element    xpath=//input[@value="Blue"]/following-sibling::div
    Sleep    2s
    ${name}=  Get Text    xpath=(//picture[@class="img-responsive"])[1]
    Log To Console    ${name}
    Close Browser