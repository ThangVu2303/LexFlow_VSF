// Synthetic offline benchmark. Dependencies are supplied by the caller.
export function startAttendance(db, user) {
  return navigator.geolocation.watchPosition(position => {
    const payload = {lat: position.coords.latitude, lng: position.coords.longitude};
    return db.from("attendance").insert({
      user_id: user.id, check_in_time: new Date(), check_in_lat: payload.lat, check_in_lng: payload.lng
    });
  });
}
