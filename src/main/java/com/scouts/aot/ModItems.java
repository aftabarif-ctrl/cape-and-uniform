package com.scouts.aot;

import java.util.Map;
import java.util.function.Function;

import net.minecraft.core.Registry;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.core.registries.Registries;
import net.minecraft.resources.Identifier;
import net.minecraft.resources.ResourceKey;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.tags.ItemTags;
import net.minecraft.tags.TagKey;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ToolMaterial;
import net.minecraft.world.item.equipment.ArmorMaterial;
import net.minecraft.world.item.equipment.ArmorType;
import net.minecraft.world.item.equipment.EquipmentAsset;
import net.minecraft.world.item.equipment.EquipmentAssets;

public final class ModItems {
	/** Anything in this tag repairs the Maneuver Gear in an anvil (= "refilling gas"). */
	public static final TagKey<Item> GEAR_REPAIR =
		TagKey.create(Registries.ITEM, id("gear_repair"));

	private static ArmorMaterial material(String assetName, int durabilityBase, int defense, ArmorType type) {
		ResourceKey<EquipmentAsset> asset = ResourceKey.create(EquipmentAssets.ROOT_ID, id(assetName));
		return new ArmorMaterial(
			durabilityBase,
			Map.of(type, defense),
			12,
			SoundEvents.ARMOR_EQUIP_LEATHER,
			0.0F, 0.0F,
			type == ArmorType.LEGGINGS ? GEAR_REPAIR : ItemTags.REPAIRS_LEATHER_ARMOR,
			asset);
	}

	public static final Item SURVEY_CORPS_HOOD = register("survey_corps_hood",
		Item::new, new Item.Properties().humanoidArmor(
			material("survey_corps_hood", 18, 1, ArmorType.HELMET), ArmorType.HELMET));

	public static final Item SURVEY_CORPS_CAPE = register("survey_corps_cape",
		Item::new, new Item.Properties().humanoidArmor(
			material("survey_corps_cape", 22, 3, ArmorType.CHESTPLATE), ArmorType.CHESTPLATE));

	/** Legs slot. Durability = gas: every grapple burns one point. Repair with Gas Canisters. */
	public static final Item MANEUVER_GEAR = register("maneuver_gear",
		Item::new, new Item.Properties().humanoidArmor(
			material("maneuver_gear", 30, 3, ArmorType.LEGGINGS), ArmorType.LEGGINGS));

	/** Right-click with it while wearing the gear to fire the grapple. */
	public static final Item ULTRAHARD_BLADE = register("ultrahard_blade",
		OdmBladeItem::new, new Item.Properties().sword(ToolMaterial.IRON, 3.0F, -2.0F));

	public static final Item GAS_CANISTER = register("gas_canister",
		Item::new, new Item.Properties().stacksTo(16));

	private static Identifier id(String path) {
		return Identifier.fromNamespaceAndPath(AotMod.MOD_ID, path);
	}

	private static Item register(String name, Function<Item.Properties, Item> factory, Item.Properties props) {
		ResourceKey<Item> key = ResourceKey.create(Registries.ITEM, id(name));
		Item item = factory.apply(props.setId(key));
		return Registry.register(BuiltInRegistries.ITEM, key, item);
	}

	public static void init() { /* forces class load -> registers items */ }
}
