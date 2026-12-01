package com.scouts.aot;

import net.fabricmc.api.ModInitializer;
import net.fabricmc.fabric.api.creativetab.v1.CreativeModeTabEvents;
import net.minecraft.world.item.CreativeModeTabs;

public class AotMod implements ModInitializer {
	public static final String MOD_ID = "aot";

	@Override
	public void onInitialize() {
		ModItems.init();

		CreativeModeTabEvents.modifyOutputEvent(CreativeModeTabs.COMBAT).register(output -> {
			output.accept(ModItems.SURVEY_CORPS_HOOD);
			output.accept(ModItems.SURVEY_CORPS_CAPE);
			output.accept(ModItems.MANEUVER_GEAR);
			output.accept(ModItems.ULTRAHARD_BLADE);
		});
		CreativeModeTabEvents.modifyOutputEvent(CreativeModeTabs.INGREDIENTS).register(output ->
			output.accept(ModItems.GAS_CANISTER));
	}
}
