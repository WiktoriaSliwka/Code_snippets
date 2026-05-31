// connecting to the api 
async function fetchLineStatus() {
  const res = await fetch('https://api.tfl.gov.uk/Line/Mode/tube/Status');
  const data = await res.json();

  lineStatus = data.map(line => {
    return {
      id: line.id,
      severity: line.lineStatuses[0].statusSeverity,
      description: line.lineStatuses[0].statusSeverityDescription
    };
});
}
//fetching all station tune branches and stations 
async function fetchAllStations(lineId) {
    const routeRes = await fetch(`https://api.tfl.gov.uk/Line/${lineId}/Route/Sequence/outbound`);
    const routeData = await routeRes.json();
    
    const stopsRes = await fetch(`https://api.tfl.gov.uk/Line/${lineId}/StopPoints`);
    const stopsData = await stopsRes.json();

    allStations[lineId] = {
        route: routeData.stopPointSequences,
        stops: stopsData.map(s => ({
            name: s.commonName,
            lat: s.lat,
            lon: s.lon,
        }))
    };
}