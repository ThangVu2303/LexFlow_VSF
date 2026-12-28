// Synthetic offline benchmark. Dependencies are supplied by the caller.
import {generate} from "../lib/model";
export async function assign(db, message) {
  const {data: staff} = await db.from("users").select("id,full_name,position");
  const roster = staff.map(employee => employee.full_name + " / " + employee.position).join("\n");
  const system = "Assign tasks using this staff list:\n" + roster;
  return generate([{role:"user", content:message}], system);
}
