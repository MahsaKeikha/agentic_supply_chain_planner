def authorize(action,human_approved=False):
 c={"place_order","commit_supplier","release_inventory","reroute_shipment"}
 return human_approved if action in c else True